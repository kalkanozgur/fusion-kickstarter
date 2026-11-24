# 06_step_export.py — Baskı yönünde STEP: geçici B-rep → dönüşüm → geçici doküman → STEP → kaydetmeden kapat
# Mod: W* (readOnly: false — geçici doküman açar; model gövdelerine DOKUNMAZ, diske dosya yazar) · Süre: dosya başına ~2–6 sn
# Çıktı: dosya|govdeler|bbox_mm|hacim_mm3   → ardından 07_step_dogrula ile geri import doğrula
# Önce: klasör + dosya adlarını kullanıcıya onaylat.
# --- AYAR ---
KLASOR = r'C:\path\to\<slug>\mechanical\export\step'      # yoksa oluşturulur
DOSYALAR = [
    # (dosya adı, [gövdeler], dönüşüm listesi, hizalama)
    # dönüşüm: ('rot', eksen(x,y,z), açı_deg, merkez_mm) | ('tas', (dx,dy,dz)_mm)
    # hizalama: None | 'zmin' (z_min=0) | 'merkez' (XY merkez 0 + z_min=0)
    ('<slug>_side_r01.step',   ['Yan'],         [('rot', (1, 0, 0), 90, (0, 0, 0))],  'merkez'),
    ('<slug>_top_r01.step',    ['Ust'],         [('rot', (1, 0, 0), 180, (0, 0, 0))], 'merkez'),
    ('<slug>_base_r01.step',   ['Alt', 'Destek_Alt'], [],                             'zmin'),
]
# ------------
import adsk.core, adsk.fusion, math, os

app = adsk.core.Application.get()
tbm = adsk.fusion.TemporaryBRepManager.get()

def govde(des, ad):
    for b in des.rootComponent.bRepBodies:
        if b.name == ad: return b
    for occ in des.rootComponent.allOccurrences:
        for b in occ.component.bRepBodies:
            if b.name == ad: return b.createForAssemblyContext(occ)
    raise Exception('govde yok: ' + ad)

def matris(donusumler):
    M = adsk.core.Matrix3D.create()
    for d in donusumler:
        m = adsk.core.Matrix3D.create()
        if d[0] == 'rot':
            m.setToRotation(math.radians(d[2]), adsk.core.Vector3D.create(*d[1]),
                            adsk.core.Point3D.create(*[v / 10 for v in d[3]]))
        else:
            m.translation = adsk.core.Vector3D.create(*[v / 10 for v in d[1]])
        M.transformBy(m)
    return M

def run(_context: str):
    src = app.activeDocument
    des = adsk.fusion.Design.cast(app.activeProduct)
    os.makedirs(KLASOR, exist_ok=True)
    for ad, govdeler, don, hiz in DOSYALAR:
        M = matris(don)
        kop = []
        for g in govdeler:
            x = tbm.copy(govde(des, g)); tbm.transform(x, M); kop.append(x)
        if hiz:
            mn = [min(getattr(k.boundingBox.minPoint, a) for k in kop) for a in 'xyz']
            mx = [max(getattr(k.boundingBox.maxPoint, a) for k in kop) for a in 'xyz']
            dx = -(mn[0] + mx[0]) / 2 if hiz == 'merkez' else 0
            dy = -(mn[1] + mx[1]) / 2 if hiz == 'merkez' else 0
            t = adsk.core.Matrix3D.create(); t.translation = adsk.core.Vector3D.create(dx, dy, -mn[2])
            for k in kop: tbm.transform(k, t)
        mn = [min(getattr(k.boundingBox.minPoint, a) for k in kop) * 10 for a in 'xyz']
        mx = [max(getattr(k.boundingBox.maxPoint, a) for k in kop) * 10 for a in 'xyz']
        yeni = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        d2 = adsk.fusion.Design.cast(app.activeProduct)
        d2.designType = adsk.fusion.DesignTypes.DirectDesignType
        for k in kop: d2.rootComponent.bRepBodies.add(k)
        yol = os.path.join(KLASOR, ad)
        em = d2.exportManager
        em.execute(em.createSTEPExportOptions(yol, d2.rootComponent))
        yeni.close(False)
        src.activate()
        print('%s|%s|%s|%.1f' % (ad, '+'.join(govdeler),
              ' x '.join('%.2f' % (mx[i] - mn[i]) for i in range(3)), sum(k.volume for k in kop) * 1000))
    print('aktif', app.activeDocument.name)
