// Ödemeyi başlatır: sepeti sunucudaki fiyat listesiyle doğrular, iyzico Checkout Form oturumu açar,
// siparişi Netlify Blobs'a "odeme-bekleniyor" olarak kaydeder ve ödeme sayfası adresini döner.
import Iyzipay from 'iyzipay';
import { getStore } from '@netlify/blobs';
import { URUNLER } from './fiyat.mjs';

const json = (veri, status = 200) =>
  new Response(JSON.stringify(veri), { status, headers: { 'Content-Type': 'application/json; charset=utf-8' } });
const temiz = (s, n = 200) => String(s ?? '').replace(/[<>]/g, '').replace(/\s+/g, ' ').trim().slice(0, n);

export default async (req, context) => {
  if (req.method !== 'POST') return json({ hata: 'Bu adres yalnızca POST kabul eder.' }, 405);
  if (!process.env.IYZICO_API_KEY || !process.env.IYZICO_SECRET_KEY) {
    return json({ hata: 'Ödeme altyapısı henüz ayarlanmadı.' }, 503);
  }

  let g;
  try { g = await req.json(); } catch { return json({ hata: 'İstek okunamadı.' }, 400); }

  // 1) Sepet: fiyatlar her zaman sunucudaki listeden alınır
  const kalemler = [];
  for (const k of Array.isArray(g.sepet) ? g.sepet : []) {
    const u = URUNLER[k?.id];
    const adet = Math.floor(Number(k?.adet));
    if (!u || !(adet >= 1 && adet <= 20)) return json({ hata: 'Sepette geçersiz bir ürün var.' }, 400);
    kalemler.push({ id: k.id, ad: u.ad, kategori: u.kategori, birim: u.fiyat, adet });
  }
  if (!kalemler.length) return json({ hata: 'Sepet boş.' }, 400);
  const RENKLER = { dogal: 'Doğal', ceviz: 'Açık ceviz', beyaz: 'Transparan beyaz', siyah: 'Transparan siyah' };
  const renk = RENKLER[g.renk] || RENKLER.dogal;
  kalemler.forEach(k => { k.renk = renk; });
  const toplam = kalemler.reduce((s, k) => s + k.birim * k.adet, 0);

  // 2) Alıcı bilgileri
  const a = g.alici || {};
  const alici = {
    ad: temiz(a.ad, 60), soyad: temiz(a.soyad, 60), eposta: temiz(a.eposta, 120), telefon: temiz(a.telefon, 16),
    il: temiz(a.il, 60), ilce: temiz(a.ilce, 60), adres: temiz(a.adres, 300), not: temiz(a.not, 300),
    tckn: /^\d{11}$/.test(a.tckn || '') ? a.tckn : '',
  };
  if (['ad', 'soyad', 'eposta', 'telefon', 'il', 'ilce', 'adres'].some(k => !alici[k])) {
    return json({ hata: 'Teslimat bilgileri eksik.' }, 400);
  }
  if (!/^\+905\d{9}$/.test(alici.telefon)) return json({ hata: 'Cep telefonu geçersiz.' }, 400);
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(alici.eposta)) return json({ hata: 'E-posta adresi geçersiz.' }, 400);

  // 3) iyzico Checkout Form
  const no = 'AYY-' + Date.now().toString(36).toUpperCase() + Math.random().toString(36).slice(2, 5).toUpperCase();
  const site = (process.env.SITE_URL || process.env.URL || new URL(req.url).origin).replace(/\/$/, '');
  const kisi = `${alici.ad} ${alici.soyad}`;
  const acikAdres = `${alici.adres}, ${alici.ilce}`;
  const istek = {
    locale: Iyzipay.LOCALE.TR,
    conversationId: no,
    price: toplam.toFixed(2),
    paidPrice: toplam.toFixed(2),
    currency: Iyzipay.CURRENCY.TRY,
    basketId: no,
    paymentGroup: Iyzipay.PAYMENT_GROUP.PRODUCT,
    callbackUrl: `${site}/api/odeme-sonuc`,
    enabledInstallments: [1, 2, 3, 6, 9],
    buyer: {
      id: no, name: alici.ad, surname: alici.soyad, gsmNumber: alici.telefon, email: alici.eposta,
      identityNumber: alici.tckn || '11111111111',   // iyzico zorunlu tutuyor; girilmediyse yer tutucu
      registrationAddress: acikAdres, ip: context.ip || '0.0.0.0', city: alici.il, country: 'Turkey',
    },
    shippingAddress: { contactName: kisi, city: alici.il, country: 'Turkey', address: acikAdres },
    billingAddress: { contactName: kisi, city: alici.il, country: 'Turkey', address: acikAdres },
    basketItems: kalemler.map((k, i) => ({
      id: `${k.id}-${i + 1}`, name: `${k.ad} – ${k.renk} (${k.adet} adet)`, category1: 'Mobilya', category2: k.kategori,
      itemType: Iyzipay.BASKET_ITEM_TYPE.PHYSICAL, price: (k.birim * k.adet).toFixed(2),
    })),
  };

  const iyzipay = new Iyzipay({
    apiKey: process.env.IYZICO_API_KEY,
    secretKey: process.env.IYZICO_SECRET_KEY,
    uri: process.env.IYZICO_BASE_URL || 'https://sandbox-api.iyzipay.com',
  });
  const sonuc = await new Promise(coz =>
    iyzipay.checkoutFormInitialize.create(istek, (hata, r) => coz(hata ? { status: 'failure', errorMessage: String(hata) } : r)));

  if (sonuc.status !== 'success' || !sonuc.paymentPageUrl) {
    console.error('iyzico başlatma hatası', sonuc.errorCode, sonuc.errorMessage);
    return json({ hata: 'Ödeme sayfası açılamadı.' }, 502);
  }

  // 4) Siparişi kaydet (ödeme sonucu gelince güncellenir)
  await getStore('siparisler').setJSON(no, {
    no, durum: 'odeme-bekleniyor', tarih: new Date().toISOString(), token: sonuc.token, kalemler, toplam, alici,
  });
  await getStore('odeme-tokenlari').set(sonuc.token, no);

  return json({ odemeSayfasi: sonuc.paymentPageUrl, siparisNo: no });
};

export const config = { path: '/api/odeme-baslat' };
