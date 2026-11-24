# 08_saveas_kopya.py — Yeni iterasyon: aktif dokümanı aynı klasöre Save As (kaynak değişmez)
# Mod: W (readOnly: false) · Süre: ~5–20 sn (bulut kaydı)
# Önce: kullanıcı onayı + 02_timeline_saglik (kaydedilmemiş değişiklik varsa SOR — kopyaya taşınır).
# Çıktı: KAYNAK ad/ver → YENI ad/ver/klasör ; aktif doküman
# --- AYAR ---
YENI_AD = '<model> r02'
ACIKLAMA = 'r01 kopyasi - r02 baslangic'
BEKLENEN_KAYNAK = '<model> r01'   # aktif doküman bu değilse dur ('' = kontrol yok)
ONAY = False                              # kullanıcı onayından sonra True yap
# ------------
import adsk.core

def run(_context: str):
    app = adsk.core.Application.get()
    doc = app.activeDocument
    if BEKLENEN_KAYNAK and doc.name != BEKLENEN_KAYNAK:
        print('DUR: aktif doküman', doc.name, '!=', BEKLENEN_KAYNAK); return
    if not ONAY:
        print('DUR: ONAY=False'); return
    kaynak_ver = doc.dataFile.versionNumber if doc.dataFile else '-'
    klasor = doc.dataFile.parentFolder
    print('KAYNAK', doc.name, 'ver', kaynak_ver, '| degisti', doc.isModified)
    doc.saveAs(YENI_AD, klasor, ACIKLAMA, '')
    yeni = app.activeDocument
    print('YENI', yeni.name, 'ver', yeni.dataFile.versionNumber if yeni.dataFile else '-',
          '| klasor', klasor.name)
