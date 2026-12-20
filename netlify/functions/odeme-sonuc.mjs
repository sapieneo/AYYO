// iyzico ödeme sayfası bitince müşteriyi buraya gönderir (POST, token ile).
// Sonucu iyzico'dan sorgular, tutarı siparişle karşılaştırır, siparişi "odendi" yapar,
// Netlify Forms üzerinden sipariş bildirimi gönderir ve müşteriyi sonuç sayfasına yönlendirir.
import Iyzipay from 'iyzipay';
import { getStore } from '@netlify/blobs';

async function bildirimGonder(site, s) {
  const alanlar = {
    'form-name': 'siparis',
    siparis_no: s.no,
    durum: 'ÖDENDİ',
    ad_soyad: `${s.alici.ad} ${s.alici.soyad}`,
    eposta: s.alici.eposta,
    telefon: s.alici.telefon,
    adres: `${s.alici.adres}, ${s.alici.ilce} / ${s.alici.il}` + (s.alici.tckn ? ` (TCKN ${s.alici.tckn})` : ''),
    urunler: s.kalemler.map(k => `${k.adet} x ${k.ad}${k.renk ? ' (' + k.renk + ')' : ''}`).join(', '),
    tutar: `${s.toplam} TL`,
    not: s.alici.not || '',
  };
  try {
    await fetch(`${site}/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: new URLSearchParams(alanlar).toString(),
    });
  } catch (e) {
    console.error('Sipariş bildirimi gönderilemedi', s.no, e);
  }
}

export default async (req) => {
  const site = (process.env.SITE_URL || process.env.URL || new URL(req.url).origin).replace(/\/$/, '');
  const git = hedef => new Response(null, { status: 303, headers: { Location: `${site}/#${hedef}` } });

  let token = null;
  if (req.method === 'POST') {
    const form = await req.formData().catch(() => null);
    token = form?.get('token');
  }
  token = token || new URL(req.url).searchParams.get('token');
  if (!token) return git('odeme-hata');

  const iyzipay = new Iyzipay({
    apiKey: process.env.IYZICO_API_KEY,
    secretKey: process.env.IYZICO_SECRET_KEY,
    uri: process.env.IYZICO_BASE_URL || 'https://sandbox-api.iyzipay.com',
  });
  const sonuc = await new Promise(coz =>
    iyzipay.checkoutForm.retrieve({ locale: Iyzipay.LOCALE.TR, token }, (hata, r) => coz(hata ? { status: 'failure' } : r)));

  const no = await getStore('odeme-tokenlari').get(token);
  const depo = getStore('siparisler');
  const s = no ? await depo.get(no, { type: 'json' }) : null;

  const odendi = sonuc.status === 'success' && sonuc.paymentStatus === 'SUCCESS'
    && s && sonuc.basketId === s.no && Number(sonuc.paidPrice) + 0.01 >= s.toplam;

  if (!odendi) {
    if (s && s.durum === 'odeme-bekleniyor') {
      await depo.setJSON(no, { ...s, durum: 'odeme-basarisiz', hata: sonuc.errorMessage || sonuc.paymentStatus || null });
    }
    return git('odeme-hata');
  }
  if (s.durum !== 'odendi') {
    const guncel = { ...s, durum: 'odendi', odemeId: sonuc.paymentId, odemeTarihi: new Date().toISOString(),
                     taksit: sonuc.installment, kartSon4: sonuc.lastFourDigits };
    await depo.setJSON(no, guncel);
    await bildirimGonder(site, guncel);
  }
  return git('siparis-tamam');
};

export const config = { path: '/api/odeme-sonuc' };
