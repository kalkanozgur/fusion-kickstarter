# 05_simetri.py — Özdeşlik kontrolü: A'yı döndür → B ile iki yönlü fark boolean (beklenen 0 / 0)
# Mod: R (readOnly: true) · Süre: çift başına ~1–4 sn
# Çıktı: A|B|eksen|aci|A-B_mm3|B-A_mm3|hacimA|hacimB
# --- AYAR ---
MERKEZ_MM = (0, 0, 0)            # dönme merkezi (ör. simetrik parçanın merkezi)
KONTROLLER = [                    # (A, B, eksen, açı_deg)
    ('Sag', 'On',   (0, 0, 1), -90),   # örnek: dört yan panel özdeşliği
    ('Sag', 'Sol',  (0, 0, 1), 180),
]
# ------------
import adsk.core, adsk.fusion, math

des = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
tbm = adsk.fusion.TemporaryBRepManager.get()
DIFF = adsk.fusion.BooleanTypes.DifferenceBooleanType

def govde(ad):
    for b in des.rootComponent.bRepBodies:
        if b.name == ad: return b
    for occ in des.rootComponent.allOccurrences:
        for b in occ.component.bRepBodies:
            if b.name == ad: return b.createForAssemblyContext(occ)
    raise Exception('govde yok: ' + ad)

def run(_context: str):
    c = adsk.core.Point3D.create(*[v / 10 for v in MERKEZ_MM])
    for a, b, eks, aci in KONTROLLER:
        A, B = govde(a), govde(b)
        m = adsk.core.Matrix3D.create()
        m.setToRotation(math.radians(aci), adsk.core.Vector3D.create(*eks), c)
        x = tbm.copy(A); tbm.transform(x, m)
        x2, y = tbm.copy(x), tbm.copy(B)
        tbm.booleanOperation(x, tbm.copy(B), DIFF)   # A' − B
        tbm.booleanOperation(y, x2, DIFF)            # B − A'
        print('%s|%s|%s|%s|%.4f|%.4f|%.3f|%.3f' % (a, b, eks, aci, x.volume * 1000, y.volume * 1000,
                                                  A.volume * 1000, B.volume * 1000))
