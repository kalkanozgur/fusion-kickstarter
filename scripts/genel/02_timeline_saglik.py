# 02_timeline_saglik.py — Doküman durumu + timeline sağlık taraması (Adım 0)
# Mod: R (readOnly: true) · Süre: < 5 sn
# Çıktı: DOC | kayıt durumu | versiyon ; TL üst satır/marker ; SORUNLU (ad, mesaj) ; BASTIRILI ; SON_N öğe
# Not: grup başlıkları sayılmaz (özyineli taranır); bastırılı öğeler ayrı listelenir.
# --- AYAR ---
SON_N = 8          # timeline sonundan listelenecek öğe sayısı (0 = yok)
# ------------
import adsk.core, adsk.fusion

H = adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState

def tara(kol, s):
    for i in range(kol.count):
        it = kol.item(i)
        if it.isGroup:
            s['grup'] += 1
            tara(adsk.fusion.TimelineGroup.cast(it), s)
            continue
        s['oge'] += 1
        if it.isSuppressed:
            s['bastirili'].append(it.name)
        elif it.healthState != H:
            s['sorunlu'].append((it.name, it.errorOrWarningMessage))

def run(_context: str):
    app = adsk.core.Application.get()
    doc = app.activeDocument
    des = adsk.fusion.Design.cast(app.activeProduct)
    print('DOC', doc.name, '| degisti', doc.isModified, '| kayitli', doc.isSaved,
          '| ver', doc.dataFile.versionNumber if doc.dataFile else '-')
    tl = des.timeline
    s = {'oge': 0, 'grup': 0, 'bastirili': [], 'sorunlu': []}
    tara(tl, s)
    print('TL ust_satir', tl.count, '| oge', s['oge'], '| grup', s['grup'], '| marker', tl.markerPosition)
    print('SORUNLU', len(s['sorunlu']), s['sorunlu'])
    print('BASTIRILI', len(s['bastirili']), s['bastirili'])
    print('BILESEN', [o.component.name for o in des.rootComponent.occurrences])
    for i in range(max(0, tl.count - SON_N), tl.count):
        it = tl.item(i)
        print(' ', i, it.name, 'GRUP' if it.isGroup else '', 'SUP' if it.isSuppressed else '')
