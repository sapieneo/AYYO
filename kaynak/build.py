# AYYO tek ürün sitesi: şablon + yasal metinler + ölçü çizimi -> public/index.html
import json, sys, pathlib
KOK = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(KOK))
from metinler import METINLER
URUN_ID, FIYAT = 'katlanir-sandalye', 5900
s = (KOK / 'index.tpl.html').read_text(encoding='utf-8')
s = (s.replace('{{METINLER}}', json.dumps(METINLER, ensure_ascii=False))
      .replace('{{CIZIM}}', (KOK / 'cizim.svg').read_text(encoding='utf-8'))
      .replace('{{URUN_ID}}', URUN_ID)
      .replace('{{FIYAT_SAYI}}', str(FIYAT))
      .replace('{{FIYAT}}', f'{FIYAT:,}'.replace(',', '.')))
assert '{{' not in s
hedef = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else KOK.parent / 'public' / 'index.html'
hedef.write_text(s, encoding='utf-8')
print('yazıldı', hedef, len(s))
