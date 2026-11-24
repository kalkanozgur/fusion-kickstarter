# 07_step_dogrula.py — STEP geri import: hacim, bbox, z_min, z=0 düz yüz alanı (tabla teması)
# Mod: R* (readOnly: false — geçici doküman açar/kapatır; modele ve dosyalara DOKUNMAZ) · Süre: dosya başına ~2–5 sn
# Çıktı: dosya|kB|govde|hacim_mm3|dx x dy x dz|z_min|z0_alan_mm2
# --- AYAR ---
KLASOR = r'C:\path\to\<slug>\mechanical\export\step'
DOSYALAR = []      # boş = klasördeki tüm .step
# ------------
import adsk.core, adsk.fusion, os

def run(_context: str):
    app = adsk.core.Application.get()
    src = app.activeDocument
    adlar = DOSYALAR or sorted(f for f in os.listdir(KLASOR) if f.lower().endswith(('.step', '.stp')))
    for fn in adlar:
        p = os.path.join(KLASOR, fn)
        doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        des = adsk.fusion.Design.cast(app.activeProduct)
        im = app.importManager
        im.importToTarget(im.createSTEPImportOptions(p), des.rootComponent)
        for comp in des.allComponents:
            for b in comp.bRepBodies:
                bb = b.boundingBox
                z0 = sum(f.area for f in b.faces
                         if f.geometry.surfaceType == adsk.core.SurfaceTypes.PlaneSurfaceType
                         and abs(f.boundingBox.minPoint.z - bb.minPoint.z) < 1e-4
                         and abs(f.boundingBox.maxPoint.z - bb.minPoint.z) < 1e-4)
                print('%s|%d|%s|%.1f|%.2f x %.2f x %.2f|%.3f|%.0f' % (
                    fn, os.path.getsize(p) // 1024, b.name, b.volume * 1000,
                    (bb.maxPoint.x - bb.minPoint.x) * 10, (bb.maxPoint.y - bb.minPoint.y) * 10,
                    (bb.maxPoint.z - bb.minPoint.z) * 10, bb.minPoint.z * 10, z0 * 100))
        doc.close(False)
    src.activate()
    print('aktif', app.activeDocument.name)
