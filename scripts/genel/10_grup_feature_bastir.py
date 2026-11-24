# 10_grup_feature_bastir.py — Timeline gruplarındaki feature'ları sondan başa bastır (grup düzeyi suppress reddedilince)
# Mod: W · Süre: ~0.2–1 sn/öğe
# Not: grupta eskiz / yapı düzlemi varsa TimelineGroup.isSuppressed "not suppression-configurable" verir → bu script.
# Çıktı: bastırılan öğeler, hedef bileşen gövde hacim farkı (mm³), hatalı öğeler.
# --- AYAR ---
BEKLENEN_DOK = '<model> r02'
GRUPLAR = ['Grup_C', 'Grup_B', 'Grup_A']  # sondan başa
ATLA = ('Sketch', 'ConstructionPlane', 'ConstructionAxis')
OCC = '<model>:1'   # hacim karşılaştırılacak occurrence ('' = kök)
DEGER = True           # True bastır, False aç
ONAY = False
# ------------
import adsk.core, adsk.fusion, time

def run(_context: str):
    t0 = time.time()
    app = adsk.core.Application.get()
    assert app.activeDocument.name == BEKLENEN_DOK, app.activeDocument.name
    assert ONAY, 'ONAY=False'
    des = adsk.fusion.Design.cast(app.activeProduct)
    comp = des.rootComponent.occurrences.itemByName(OCC).component if OCC else des.rootComponent
    vols = lambda: {b.name: round(b.volume * 1000, 1) for b in comp.bRepBodies}
    v0 = vols()
    tl = des.timeline
    for ad in GRUPLAR:
        g = [tl.timelineGroups.item(i) for i in range(tl.timelineGroups.count) if tl.timelineGroups.item(i).name == ad]
        assert len(g) == 1, ad
        g = g[0]
        for it in reversed([g.item(j) for j in range(g.count)]):
            typ = it.entity.objectType.split('::')[-1] if it.entity else '-'
            if typ in ATLA: continue
            it.isSuppressed = DEGER
            print('SUP' if DEGER else 'UNSUP', ad[:20], it.name, typ, round(time.time() - t0, 1))
    v1 = vols()
    for k in v0:
        if v1.get(k) != v0[k]: print('V', k, v0[k], '->', v1.get(k))
    bad = [(i, tl.item(i).name) for i in range(tl.count) if not tl.item(i).isGroup and tl.item(i).healthState != 0]
    print('BAD', bad, '| t', round(time.time() - t0, 1))
