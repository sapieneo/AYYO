"""Yasal metin taslaklari. [Koseli parantez] alanlar yayindan once doldurulmali; metinler hukuki kontrolden gecmeli."""
SATICI = """<p><strong>Satıcı:</strong> Ceyhun Can Yalçın (AYYO)<br>
<strong>Adres:</strong> Hurma Mah. 223 Sk. Gardenya Evleri F Blok No: 11 F D: 2, 07130 Konyaaltı / Antalya<br>
<strong>Telefon:</strong> <a href="tel:+905388949861">0538 894 98 61</a> &nbsp; <strong>E-posta:</strong> <a href="mailto:info@ayyo.online">info@ayyo.online</a><br>
<strong>Vergi dairesi:</strong> Üçkapılar V.D.</p>"""

METINLER = {
'mesafeli-satis': f"""<h1>Mesafeli satış sözleşmesi</h1>
<p class="tarih">Son güncelleme: 19.12.2026</p>
<h2>1. Taraflar</h2>{SATICI}
<p><strong>Alıcı:</strong> Sipariş formunda adı, adresi ve iletişim bilgileri yer alan kişi.</p>
<h2>2. Konu</h2>
<p>Bu sözleşme, Alıcının AYYO internet sitesinden elektronik ortamda sipariş verdiği ürünlerin satışı ve teslimine ilişkin tarafların hak ve yükümlülüklerini, 6502 sayılı Tüketicinin Korunması Hakkında Kanun ve Mesafeli Sözleşmeler Yönetmeliği hükümlerine göre düzenler.</p>
<h2>3. Ürün, fiyat ve ödeme</h2>
<p>Ürünlerin adı, adedi, KDV dahil satış fiyatı ve ödeme bilgisi sipariş özetinde ve Alıcıya gönderilen sipariş onay e-postasında yer alır. Türkiye içi kargo ücretsizdir. Ödeme kredi kartı veya banka kartıyla, iyzico ödeme altyapısı üzerinden alınır; kart bilgileri Satıcıya iletilmez.</p>
<h2>4. Teslimat</h2>
<p>Ürün, ödemenin onaylanmasından sonra en geç 5 iş günü içinde kargoya verilir ve Alıcının bildirdiği adrese teslim edilir. Teslim süresi yasal 30 günlük süreyi aşamaz. Teslimat sırasında hasarlı görülen paket için kargo görevlisine tutanak tutturulmalıdır.</p>
<h2>5. Cayma hakkı</h2>
<p>Alıcı, ürünü teslim aldığı tarihten itibaren 14 gün içinde herhangi bir gerekçe göstermeden ve cezai şart ödemeden sözleşmeden cayabilir. Cayma bildirimi info@ayyo.online adresine yazılı olarak yapılır. Ürün, bildirimden itibaren 10 gün içinde, katlanmış halde ve mümkünse orijinal kutusunda iade edilir. Satıcı, iade ürünün kendisine ulaşmasından itibaren 14 gün içinde ödemeyi Alıcının kullandığı karta iade eder.</p>
<h2>6. Garanti ve ayıplı mal</h2>
<p>Ürünler üretim hatalarına karşı 2 yıl garantilidir. Ayıplı ürün durumunda Alıcı, 6502 sayılı Kanun'un 11. maddesindeki seçimlik haklarını kullanabilir. Kullanım hatası, dış mekânda kullanım, neme veya darbeye bağlı hasarlar garanti kapsamında değildir.</p>
<h2>7. Uyuşmazlık</h2>
<p>Bu sözleşmeden doğan uyuşmazlıklarda, Ticaret Bakanlığınca her yıl ilan edilen parasal sınırlar içinde Alıcının yerleşim yerindeki Tüketici Hakem Heyetleri, bu sınırları aşan durumlarda Tüketici Mahkemeleri yetkilidir.</p>
<h2>8. Yürürlük</h2>
<p>Alıcı, siparişi onaylamadan önce bu sözleşmeyi ve ön bilgilendirme formunu okuduğunu ve kabul ettiğini onaylar. Sözleşme, siparişin onaylandığı anda yürürlüğe girer.</p>""",

'on-bilgilendirme': f"""<h1>Ön bilgilendirme formu</h1>
<p class="tarih">Son güncelleme: 19.12.2026</p>
<h2>Satıcı bilgileri</h2>{SATICI}
<h2>Ürünün temel nitelikleri</h2>
<p>Ürünlerin ölçüleri ve malzemesi ürün sayfasında yer alır. AYYO katlanır sandalye, tabure ve bar taburesi 24 mm huş kontrplaktan üretilir; kurulu ve katlanmış olarak, düz kutuda gönderilir. Bar taburesinin ayaklığı paslanmaz çelik borudur.</p>
<h2>Fiyat ve ödeme</h2>
<p>Ürün sayfasında ve sipariş özetinde gösterilen fiyatlara KDV dahildir. Türkiye içi kargo ücretsizdir. Ödeme, iyzico güvenli ödeme sayfasında kredi kartı veya banka kartıyla yapılır; taksit seçenekleri ödeme sayfasında gösterilir.</p>
<h2>Teslimat</h2>
<p>Sipariş, ödeme onayından sonra en geç 5 iş günü içinde kargoya verilir. Kargo takip numarası e-posta ile bildirilir.</p>
<h2>Cayma hakkı</h2>
<p>Teslimden itibaren 14 gün içinde gerekçe göstermeden cayma hakkınız vardır. Ayrıntılar için <a href="#iade">iade ve cayma hakkı</a> sayfasına bakın.</p>
<h2>Şikâyet ve itiraz</h2>
<p>Şikâyetlerinizi info@ayyo.online adresine iletebilirsiniz. Uyuşmazlıklarda Tüketici Hakem Heyetleri ve Tüketici Mahkemeleri yetkilidir.</p>""",

'iade': """<h1>İade ve cayma hakkı</h1>
<p class="tarih">Son güncelleme: 19.12.2026</p>
<h2>14 gün içinde iade</h2>
<p>Ürünü teslim aldığınız günden itibaren 14 gün içinde, sebep belirtmeden iade edebilirsiniz. Bunun için info@ayyo.online adresine sipariş numaranızla birlikte yazmanız yeterli.</p>
<h2>Ürünü nasıl gönderirim?</h2>
<p>Ürünü katlayıp mümkünse geldiği kutuya koyun. Size bir kargo iade kodu göndeririz; iade kargosu ücretsizdir.</p>
<h2>Paranız ne zaman iade edilir?</h2>
<p>Ürün atölyemize ulaştıktan sonra en geç 14 gün içinde, ödemeyi yaptığınız karta iade edilir. Paranın hesabınıza geçme süresi bankanıza bağlıdır.</p>
<h2>Hasarlı veya eksik parça</h2>
<p>Kutu hasarlı geldiyse kargo görevlisine tutanak tutturun. Eksik ya da hasarlı parça için fotoğrafla birlikte bize yazın; parçayı ücretsiz göndeririz.</p>""",

'kvkk': f"""<h1>KVKK aydınlatma metni</h1>
<p class="tarih">Son güncelleme: 19.12.2026</p>
<p>6698 sayılı Kişisel Verilerin Korunması Kanunu uyarınca veri sorumlusu sıfatıyla Ceyhun Can Yalçın olarak, kişisel verilerinizi aşağıda açıklanan kapsamda işliyoruz.</p>
<h2>İşlenen veriler</h2>
<p>Ad, soyad, e-posta, telefon, teslimat ve fatura adresi, isteğe bağlı olarak TC kimlik numarası, sipariş ve işlem bilgileri. Kart bilgileriniz tarafımızca işlenmez; ödeme iyzico tarafından alınır.</p>
<h2>İşleme amaçları ve hukuki sebep</h2>
<p>Siparişinizin alınması, teslimi, faturalandırılması, iade ve garanti süreçlerinin yürütülmesi ile yasal yükümlülüklerimizin yerine getirilmesi. Hukuki sebepler: sözleşmenin kurulması ve ifası, hukuki yükümlülük ve meşru menfaat (KVKK m.5/2-c, ç, f).</p>
<h2>Aktarım</h2>
<p>Verileriniz yalnızca bu amaçlarla sınırlı olarak kargo şirketine, ödeme kuruluşu iyzico'ya, e-fatura hizmet sağlayıcısına ve yasal olarak yetkili kamu kurumlarına aktarılır.</p>
<h2>Haklarınız</h2>
<p>KVKK m.11 kapsamındaki haklarınız için info@ayyo.online adresine yazabilirsiniz. Başvurunuz en geç 30 gün içinde yanıtlanır.</p>
{SATICI}""",

'gizlilik': """<h1>Gizlilik ve çerezler</h1>
<p class="tarih">Son güncelleme: 19.12.2026</p>
<p>Bu site reklam veya takip çerezi kullanmaz. Ödeme sonucunu gösterebilmek için sipariş numaranız yalnızca tarayıcınızda, kısa bir süre saklanır.</p>
<p>Ödeme sırasında iyzico'nun ödeme sayfası, güvenlik ve dolandırıcılık önleme amacıyla kendi zorunlu çerezlerini kullanabilir.</p>
<p>Yazı tipleri ve görseller kendi sunucumuzdan yüklenir; ziyaretiniz üçüncü taraf sunuculara bildirilmez.</p>""",
}
