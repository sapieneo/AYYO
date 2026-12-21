# AYYO katlanır seri sitesi: şablon + yasal metinler + ölçü çizimi -> public/index.html
# Fiyat değiştirirseniz netlify/functions/fiyat.mjs içindeki fiyatı da aynı yapın.
import json, sys, pathlib, html
KOK = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(KOK))
from metinler import METINLER

URUNLER = [
    dict(id='katlanir-sandalye', ad='AYYO Katlanır Sandalye', fiyat=5900, img='img/kat-siparis-v5-500.webp'),
    dict(id='katlanir-tabure', ad='AYYO Katlanır Tabure', fiyat=4400, img='img/xt-siparis-v5-500.webp'),
    dict(id='katlanir-bar', ad='AYYO Katlanır Bar Taburesi', fiyat=5400, img='img/xb-siparis-v5-500.webp'),
]
tl = lambda n: f'{n:,}'.replace(',', '.')
F = {u['id']: u['fiyat'] for u in URUNLER}


def kalem(u):
    ilk = u['id'] == 'katlanir-sandalye'
    return (f'<div class="kalem" data-id="{u["id"]}"{"" if ilk else " data-bos"}>'
            f'<img src="{u["img"]}" width="64" height="64" alt="" loading="lazy" decoding="async">'
            f'<div><span class="ad">{html.escape(u["ad"])}</span><span class="birim">{tl(u["fiyat"])} TL</span></div>'
            f'<div class="adet" role="group" aria-label="{html.escape(u["ad"])} adedi">'
            f'<button type="button" data-azalt aria-label="Bir azalt">−</button>'
            f'<output aria-live="polite">{1 if ilk else 0}</output>'
            f'<button type="button" data-arttir aria-label="Bir arttır">+</button></div></div>')


s = (KOK / 'index.tpl.html').read_text(encoding='utf-8')
s = (s.replace('{{METINLER}}', json.dumps(METINLER, ensure_ascii=False))
      .replace('{{CIZIM}}', (KOK / 'cizim.svg').read_text(encoding='utf-8'))
      .replace('{{URUNLER}}', json.dumps([dict(id=u['id'], fiyat=u['fiyat']) for u in URUNLER]))
      .replace('{{SEPET}}', ''.join(kalem(u) for u in URUNLER))
      .replace('{{FIYAT_XT}}', tl(F['katlanir-tabure']))
      .replace('{{FIYAT_XB}}', tl(F['katlanir-bar']))
      .replace('{{FIYAT}}', tl(F['katlanir-sandalye'])))
assert '{{' not in s, s[s.index('{{'):s.index('{{') + 40]
hedef = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else KOK.parent / 'public' / 'index.html'
hedef.write_text(s, encoding='utf-8')
print('yazıldı', hedef, len(s))
