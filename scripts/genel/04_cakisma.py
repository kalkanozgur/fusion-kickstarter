# 04_cakisma.py — Gövde çiftleri çakışma hacmi (geçici B-rep ∩), opsiyonel takma yolu taraması
# Mod: R (readOnly: true) · Süre: çift başına ~0.2–2 sn
# Çıktı: A|B|kesisim_mm3   (beklenen 0)  ;  YOL satırları: A|B|dz_mm|aci_deg|kesisim_mm3
# Not: occurrence içindeki gövdeler assembly bağlamında (dünya koordinatı) kopyalanır.
# --- AYAR ---
CIFTLER = [('Govde_A', 'Govde_B'), ('Govde_A', 'Govde_C')]
# Takma yolu: hareketli gövde B, sabit A; eksen Z, merkez (mm). Boş liste = tarama yok.
YOL = {'cift': ('Govde_B', 'Govde_A'), 'merkez_mm': (0, 0, 0),
       'adimlar': []}  # ör. [(dz_mm, aci_deg), (-17, -60), (-8, -60), (0, -60), (0, -30), (0, 0), (0, 5), (-1, 0)]
# ------------
import adsk.core, adsk.fusion, math

des = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
tbm = adsk.fusion.TemporaryBRepManager.get()

def govde(ad):
    for b in des.rootComponent.bRepBodies:
        if b.name == ad: return b
    for occ in des.rootComponent.allOccurrences:
        for b in occ.component.bRepBodies:
            if b.name == ad: return b.createForAssemblyContext(occ)
    raise Exception('govde yok: ' + ad)

def kesisim(a, b):
    x = tbm.copy(a)
    tbm.booleanOperation(x, tbm.copy(b), adsk.fusion.BooleanTypes.IntersectionBooleanType)
    return x.volume * 1000

def run(_context: str):
    for a, b in CIFTLER:
        print('%s|%s|%.4f' % (a, b, kesisim(govde(a), govde(b))))
    if YOL['adimlar']:
        A, B = govde(YOL['cift'][0]), govde(YOL['cift'][1])
        c = adsk.core.Point3D.create(*[v / 10 for v in YOL['merkez_mm']])
        for dz, aci in YOL['adimlar']:
            x = tbm.copy(B)
            m = adsk.core.Matrix3D.create()
            m.setToRotation(math.radians(aci), adsk.core.Vector3D.create(0, 0, 1), c)
            t = adsk.core.Matrix3D.create(); t.translation = adsk.core.Vector3D.create(0, 0, dz / 10)
            m.transformBy(t); tbm.transform(x, m)
            tbm.booleanOperation(x, tbm.copy(A), adsk.fusion.BooleanTypes.IntersectionBooleanType)
            print('YOL|%s|%s|%s|%s|%.4f' % (YOL['cift'][0], YOL['cift'][1], dz, aci, x.volume * 1000))
