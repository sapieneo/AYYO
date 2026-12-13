# AYYO Katlanır Sandalye sitesi

Statik site (`public/`): AYYO katlanır seri (sandalye, tabure, bar taburesi). Kartla ödeme için iki Netlify fonksiyonu (`netlify/functions/`).
Ödemeyi iyzico Checkout Form alır. Kart bilgisi sitemize hiç gelmez.

## Klasörler

| Yol | Ne işe yarar |
|---|---|
| `public/index.html` | Site: ürün tanıtımı, sipariş ve ödeme formu, sözleşmeler (kaynak/build.py üretir) |
| `public/img/` | Ürün görselleri (Runware ile üretilmiş fotogerçekçi çekimler, WebP, birkaç boyutta) |
| `public/fonts/` | Yazı tipleri (OFL lisanslı, kendi sunucumuzdan yüklenir) |
| `netlify/functions/fiyat.mjs` | **Sunucudaki fiyat listesi.** Ödeme tutarı buradan hesaplanır |
| `netlify/functions/odeme-baslat.mjs` | Sepeti doğrular, iyzico ödeme sayfasını açar, siparişi kaydeder |
| `netlify/functions/odeme-sonuc.mjs` | iyzico dönüşünü doğrular, siparişi "ödendi" yapar, bildirim yollar |
| `kaynak/` | Siteyi üreten dosyalar: `index.tpl.html` (şablon), `metinler.py` (sözleşmeler), `cizim.svg` (ölçü çizimi), `build.py`. Değişiklikten sonra `python3 kaynak/build.py` |

## Yayına alma (Netlify)

1. **iyzico hesabı**: iyzico.com üzerinden üye işyeri başvurusu yapın. Onay gelene kadar
   sandbox (test) hesabıyla deneyin: sandbox-merchant.iyzipay.com
2. **Netlify'a yükleme**: Bu klasörü GitHub'a koyup Netlify'da "Import from Git" ile bağlayın
   (fonksiyonlar için `npm install` gerekir; Netlify bunu kendisi yapar).
3. **Ortam değişkenleri** (Netlify → Site configuration → Environment variables):

   | Değişken | Değer |
   |---|---|
   | `IYZICO_API_KEY` | iyzico panelindeki API anahtarı |
   | `IYZICO_SECRET_KEY` | iyzico panelindeki güvenlik anahtarı |
   | `IYZICO_BASE_URL` | Test: `https://sandbox-api.iyzipay.com` — Canlı: `https://api.iyzipay.com` |
   | `SITE_URL` | Alan adınız, ör. `https://ayyo.com.tr` (boşsa Netlify adresi kullanılır) |

4. **Sipariş bildirimi**: Netlify → Forms → "siparis" formu → Notifications → e-posta adresinizi ekleyin.
   Ödenen her sipariş (ad, telefon, adres, ürünler, tutar) bu adrese gelir. Tüm siparişler ayrıca
   iyzico panelinde ve Netlify Blobs'taki `siparisler` deposunda durur.
5. **Test**: Sandbox anahtarlarıyla, iyzico'nun dokümanlarındaki test kartlarıyla birkaç sipariş deneyin.
   Başarılı ödemede `#siparis-tamam`, başarısızda `#odeme-hata` sayfası açılmalı.

## Canlıya geçmeden önce

- `public/index.html` içindeki **[köşeli parantez]** alanlarını doldurun: firma unvanı, adres,
  telefon, e-posta, vergi no, MERSİS.
- Sözleşme metinleri **taslaktır**; bir hukukçuya kontrol ettirin.
- **ETBİS** kaydı (Ticaret Bakanlığı e-ticaret bilgi sistemi) zorunludur.
- iyzico, sitenin alt kısmında kendi **logo bandını** istiyor; panelden indirip alt bilgiye ekleyin.
- Fatura: e-arşiv fatura altyapınızı (muhasebe programı / entegratör) bağlayın.
- Fiyatlar ve bazı metinler (vernik türü, kargo süresi, ücretsiz kargo) yer tutucudur; kendi değerlerinizi yazın.

## Fiyat değiştirmek

Fiyat iki yerde durur ve **ikisi aynı olmalı**:
`kaynak/build.py` içindeki `FIYAT` (sitede görünen) ve `netlify/functions/fiyat.mjs` (tahsil edilen).
İkisini de değiştirip `python3 kaynak/build.py` çalıştırın.

## Marka adını değiştirmek

`AYYO` / `ayyo` geçen yerleri bulup değiştirin (`public/index.html`, `favicon.svg`,
`netlify/functions/odeme-baslat.mjs` içindeki `AYY-` sipariş öneki, bu dosya).
