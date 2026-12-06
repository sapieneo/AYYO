"""Tek kaynak: urun verisi -> site (JS) ve odeme fonksiyonu (sunucu fiyat listesi)."""
import json

URUNLER = [
    dict(id='bitez', ad='BİTEZ', tur='Sandalye', fiyat=6900,
         kisa='Öne yatık tek panel, iki yan taşıyıcı ve yuvarlak oturak.',
         aciklama=['Ön panel sandalyenin hem ayağı hem sırtı. Zemine 65 derecelik açıyla basar. İki yan taşıyıcı panelin penceresinden ve yuvalarından geçer, oturak bunların üstüne oturur.',
                   'Oturak ve sırt altı konfirmat vidayla taşıyıcılara bağlanır. Vidalar ve alyan anahtarı kutudadır.'],
         olcu=[['Genişlik', '44 cm'], ['Derinlik', '53 cm'], ['Yükseklik', '79 cm'], ['Oturma yüksekliği', '45 cm']],
         kutu='90 × 51 × 10 cm', kg='6,9 kg', parca='4 parça, 6 vida', kurulum='3 dakika', alet='Alyan anahtarı (kutuda)'),
    dict(id='yali', ad='YALI', tur='Raf', fiyat=5400,
         kisa='Dört dikme, üç raf. Rafların kulakları dikmelerden dışarı taşar.',
         aciklama=['Her rafın köşelerinde birer kulak var. Kulaklar dikmelerdeki deliklerden geçer ve yuvarlak uçlarıyla dışarıda görünür kalır. Raflar yerine oturduğunda dikmeleri birbirine kilitler; vida ya da tutkal gerekmez.',
                   'Kanepe yanında sehpa, yatak başında komodin, antrede ayakkabılık olarak kullanılabilir.'],
         olcu=[['Genişlik', '60 cm'], ['Derinlik', '42 cm'], ['Yükseklik', '52 cm'], ['Raf arası', '18 cm']],
         kutu='63 × 45 × 16 cm', kg='9,5 kg', parca='7 parça', kurulum='5 dakika', alet='Gerekmez; lastik tokmak işi kolaylaştırır'),
    dict(id='gumusluk', ad='GÜMÜŞLÜK', tur='Orta sehpa', fiyat=7200,
         kisa='70 cm yuvarlak tabla ve kancalı dört ayak.',
         aciklama=['Ayakların üst ucu kanca biçiminde kesildi. Her ayak tablanın kenarını dışarıdan kavrar; tablanın ağırlığı ayakları içe doğru yaslar ve sehpa sabit durur.',
                   'Sehpayı taşırken tablanın altından, ayaklara yakın yerden tutun.'],
         olcu=[['Tabla çapı', '70 cm'], ['Ayaklarla genişlik', '76 cm'], ['Tabla yüksekliği', '42 cm']],
         kutu='73 × 73 × 12 cm', kg='6,6 kg', parca='5 parça', kurulum='1 dakika', alet='Gerekmez'),
    dict(id='turgut', ad='TURGUT', tur='Tabure', fiyat=3900,
         kisa='Ortadan çaprazlanan iki panel ve renkli oturak.',
         aciklama=['İki ayak paneli, damla biçimli pencerelerinin üstünden ve altından birbirine geçer. Oturaktaki dört yuva panellerin kulaklarını alır; kulak uçları oturak yüzeyiyle aynı hizada kalır.',
                   'Oturağın üst yüzü begonvil renginde HPL kaplıdır. Su lekesine ve çizilmeye karşı dayanıklıdır.'],
         olcu=[['Oturak çapı', '33 cm'], ['Genişlik', '37 cm'], ['Yükseklik', '46 cm']],
         kutu='49 × 41 × 8 cm', kg='4,3 kg', parca='3 parça', kurulum='1 dakika', alet='Gerekmez'),
    dict(id='ortakent', ad='ORTAKENT', tur='Tekli koltuk', fiyat=14900,
         kisa='Geniş oturak, yatık sırt, pimle kilitlenen yanlar.',
         aciklama=['Oturağın ve sırtlığın kenarlarındaki diller yan panellerdeki yuvalardan geçip dışarı taşar. Her dile bir kayın pim çakılır; pim yan paneli içe doğru sıkıştırır ve koltuk sallanmaz.',
                   'Sırtlık dikeyden 15 derece geriye yatık, oturak 5 derece eğimli. Yan paneller kolçak yüksekliğinde ve üstlerinde birer taşıma tutamağı var.'],
         olcu=[['Genişlik', '60 cm (dillerle 65 cm)'], ['Derinlik', '62 cm'], ['Yükseklik', '81 cm'], ['Oturma yüksekliği', '40 cm'], ['Kolçak yüksekliği', '64 cm']],
         kutu='68 × 65 × 10 cm', kg='15 kg', parca='4 parça, 8 kayın pim', kurulum='10 dakika', alet='Çekiç'),
]

if __name__ == '__main__':
    json.dump(URUNLER, open('urunler.json', 'w'), ensure_ascii=False, indent=1)
    fiyat = {u['id']: dict(ad=f"{u['ad']} {u['tur'].lower()}", fiyat=u['fiyat'], kategori=u['tur']) for u in URUNLER}
    open('../netlify/functions/fiyat.mjs', 'w').write(
        '// Sunucu tarafı fiyat listesi. Fiyat değiştirince urunler.py ile birlikte güncelleyin.\n'
        'export const URUNLER = ' + json.dumps(fiyat, ensure_ascii=False, indent=1) + ';\n')
    print('ok')
