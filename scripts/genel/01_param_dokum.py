# 01_param_dokum.py — User parametre dökümü
# Mod: R (readOnly: true) · Süre: < 2 sn
# Çıktı: DOC satırı + her parametre için  ad|ifade|değer|birim|açıklama|bağ
#   değer mm / deg'e çevrilir; bağ = ifadesinde bu parametreyi kullanan parametre sayısı
# --- AYAR ---
ONEK = ()          # boş = hepsi; ör. ('gc_', 'kose_', 'ue_') yalnız bu önekler
# ------------
import adsk.core, adsk.fusion, math

def run(_context: str):
    app = adsk.core.Application.get()
    des = adsk.fusion.Design.cast(app.activeProduct)
    doc = app.activeDocument
    print('DOC', doc.name, 'ver', doc.dataFile.versionNumber if doc.dataFile else '-',
          'n', des.userParameters.count)
    for p in des.userParameters:
        if ONEK and not p.name.startswith(ONEK):
            continue
        if p.unit in ('mm', 'cm', 'm', 'in'): v = round(p.value * 10, 4)
        elif p.unit == 'deg': v = round(math.degrees(p.value), 4)
        else: v = round(p.value, 4)
        print('|'.join([p.name, p.expression, str(v), p.unit or '-',
                        (p.comment or '').replace('|', '/'), str(p.dependentParameters.count)]))
