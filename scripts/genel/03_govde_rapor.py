# 03_govde_rapor.py — Gövde hacmi (çok yüksek doğruluk), yüz/kenar/lump, bbox, görünürlük
# Mod: R (readOnly: true) · Süre: gövde başına ~0.5–3 sn (fillet/tuğla çoksa artar)
# Çıktı: bilesen|govde|hacim_mm3|yuz|kenar|lump|bbox_min(x,y,z)|bbox_max(x,y,z)|gorunur
# --- AYAR ---
GOVDELER = []                 # boş = tüm gövdeler; ör. ['Ust', 'Sag', 'Alt2']
ATLA_ONEK = ('Takim',)        # bu öneklerle başlayan gövdeleri atla (takım gövdeleri)
DOGRULUK = 'VeryHigh'         # 'VeryHigh' | 'High' | 'Medium' (çok gövdede süreyi düşürmek için)
# ------------
import adsk.core, adsk.fusion

def run(_context: str):
    des = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    acc = getattr(adsk.fusion.CalculationAccuracy, DOGRULUK + 'CalculationAccuracy')
    print('bilesen|govde|hacim_mm3|yuz|kenar|lump|bbox_min|bbox_max|gorunur')
    for comp in des.allComponents:
        for b in comp.bRepBodies:
            if GOVDELER and b.name not in GOVDELER: continue
            if not GOVDELER and b.name.startswith(ATLA_ONEK): continue
            v = b.getPhysicalProperties(acc).volume * 1000
            bb = b.boundingBox
            mn = tuple(round(c * 10, 3) for c in (bb.minPoint.x, bb.minPoint.y, bb.minPoint.z))
            mx = tuple(round(c * 10, 3) for c in (bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z))
            print('|'.join(map(str, [comp.name, b.name, round(v, 3), b.faces.count, b.edges.count,
                                     b.lumps.count, mn, mx, b.isLightBulbOn])))
