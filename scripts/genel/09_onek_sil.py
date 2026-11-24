# 09_onek_sil.py — Ada göre öneki eşleşen timeline öğelerini sondan başa sil (süre korumalı, tekrar çalıştırılabilir)
# Mod: W · Süre: ≤ LIMIT sn (~0.5 sn/öğe)
# Önce: silinecek öğelerin arkasında bağımlı öğe olmadığını kontrol et; onay al.
# Çıktı: silinen n / toplam, süre. "silinen < toplam" ise aynı script'i tekrar çalıştır.
# --- AYAR ---
BEKLENEN_DOK = '<model> r02'
ONEK = 'Eski_Ozellik_'
LIMIT = 45            # sn; MCP 60 sn sınırı
ONAY = False
# ------------
import adsk.core, adsk.fusion, time

def _items(g):
    for j in range(g.count):
        it = g.item(j)
        if it.isGroup:
            yield from _items(adsk.fusion.TimelineGroup.cast(it))
        else:
            yield it

def run(_context: str):
    t0 = time.time()
    app = adsk.core.Application.get()
    assert app.activeDocument.name == BEKLENEN_DOK, app.activeDocument.name
    assert ONAY, 'ONAY=False'
    des = adsk.fusion.Design.cast(app.activeProduct)
    hedef = [it for it in _items(des.timeline) if it.name.startswith(ONEK)]
    n = 0
    for it in reversed(hedef):
        if time.time() - t0 > LIMIT: break
        assert it.entity.deleteMe(), it.name
        n += 1
    print('silinen', n, '/', len(hedef), '| t', round(time.time() - t0, 1))
