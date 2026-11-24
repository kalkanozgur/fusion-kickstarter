# Fusion MCP script kütüphanesi — INDEX

Konum: `SCRIPT_LIB` (bu klasörü oraya kopyala) · Kural: `fusion-kickstarter` skill > `references/fusion-calisma.md` §8.
Çalıştırma: `fusion_mcp_execute`, `featureType: "script"`, `object: {script: <dosya içeriği>, readOnly: <R ise true>}`.
Yalnız `# --- AYAR ---` bloğunu değiştir; kodu yeniden yazma. Süre ≤ 60 sn. AYAR'daki `<slug>`, `<model>`, gövde adları örnektir.

## Mod
| Kod | Anlam |
|---|---|
| R | `readOnly: true`, hiçbir şeye yazmaz |
| R* | geçici doküman açıp kapatır, model ve dosyaya dokunmaz (`readOnly: false` gerekir) |
| W* | model gövdelerine dokunmaz, diske dosya yazar → önce onay |
| W | modeli / Fusion dosyasını değiştirir → önce onay + `ONAY = True` |

## genel/ — yeniden kullanılabilir
| Dosya | Mod | Ne yapar | AYAR | Durum |
|---|---|---|---|---|
| `01_param_dokum.py` | R | User parametre dökümü `ad\|ifade\|değer\|birim\|açıklama\|bağ` | `ONEK` | ✅ gerçek projede çalıştı |
| `02_timeline_saglik.py` | R | Doküman/kayıt/versiyon, timeline özyineli sağlık, bastırılı liste, son N öğe | `SON_N` | ⚠ kalıp çalıştı, dosya hali test edilmedi |
| `03_govde_rapor.py` | R | Hacim (VeryHigh), yüz/kenar/lump, bbox, görünürlük | `GOVDELER`, `ATLA_ONEK`, `DOGRULUK` | ⚠ test edilmedi |
| `04_cakisma.py` | R | Gövde çiftleri ∩ hacmi + opsiyonel takma yolu (dz, açı) taraması | `CIFTLER`, `YOL` | ⚠ kalıp çalıştı (bayonet testi), dosya hali test edilmedi |
| `05_simetri.py` | R | A'yı döndür → B ile iki yönlü fark boolean | `MERKEZ_MM`, `KONTROLLER` | ⚠ kalıp çalıştı, dosya hali test edilmedi |
| `06_step_export.py` | W* | Geçici B-rep → dönüşüm + hizalama → geçici doküman → STEP | `KLASOR`, `DOSYALAR` | ⚠ kalıp çalıştı, dosya hali test edilmedi |
| `07_step_dogrula.py` | R* | STEP geri import: hacim, bbox, z_min, z=0 temas alanı | `KLASOR`, `DOSYALAR` | ⚠ kalıp çalıştı, dosya hali test edilmedi |
| `08_saveas_kopya.py` | W | Aynı klasöre Save As + açıklama; kaynak adı ve `ONAY` korumalı | `YENI_AD`, `ACIKLAMA`, `BEKLENEN_KAYNAK`, `ONAY` | ✅ gerçek projede çalıştı |
| `09_onek_sil.py` | W | Ad öneki eşleşen timeline öğelerini sondan başa sil, süre korumalı (tekrar çalıştır) | `BEKLENEN_DOK`, `ONEK`, `LIMIT`, `ONAY` | ✅ kalıp çalıştı (143 öğe); dosya hali test edilmedi |
| `10_grup_feature_bastir.py` | W | Grup feature'larını sondan başa bastır/aç (eskiz/düzlem atla) + hacim farkı | `GRUPLAR`, `ATLA`, `OCC`, `DEGER`, `ONAY` | ✅ kalıp çalıştı (16 öğe); dosya hali test edilmedi |

Yeni genel script → buraya tek satır ekle. Projeye özel script'ler projede kalır: `<proje>/mechanical/cad/scripts/YYYY-MM-DD_<konu>.py`.

## Bilinen tuzaklar (script yazarken)
- İç birim cm / cm³ / rad → rapor mm / mm³ / °.
- Occurrence içindeki gövde: `createForAssemblyContext(occ)` ile kopyala (dünya koordinatı); `measureMinimumDistance` proxy'siz sessizce başarısız olabilir.
- Açık timeline grubunda `TimelineGroup.index` / `deleteMe` hata verir → önce `isCollapsed = True`.
- Ağır dosyada `isSuppressed` döngüsü her atamada tam recompute → 60 sn aşılır, Fusion çökebilir.
- Var olan feature'ın `participantBodies`'ini sonradan değiştirme (gövde bozuldu) → yeni feature oluştur.
- Araç gövdelerini 0.02 mm gömülü üret (temas toleransı Join'i boşa düşürür).
- `ThroughAll` "No target body" → mesafeli extent.
- `sketchLines.addTwoPointRectangle` API'de yatay/düşey kısıt **eklemiyor** → `addHorizontal`/`addVertical` elle, yoksa `isFullyConstrained` False.
- İçinde eskiz / yapı düzlemi olan grupta `TimelineGroup.isSuppressed` → "not suppression-configurable" → feature'ları tek tek bastır (`10_`).
- Referanslı bileşende `Occurrence.breakLink()` çalışır; alt dosyanın timeline'ı tek düz grup olarak gelir (`GroupNN`), iç grup başlıkları boş kalır → `deleteMe(False)` ile sil.
- `TimelineGroup.deleteMe(True/False)` kapalı grupta da `InternalValidationError : res` verebilir → grup içindeki feature `entity.deleteMe()` sondan başa; boşalan grup kendiliğinden kalkar.
- `ChamferEdgeSet.edges` / `FilletEdgeSet.edges` okumak rollback ister → readOnly script'te okunamaz (`Didn't roll editing feature back`).
- `TimelineObject.isSuppressed` boş grupta `InternalValidationError !features.empty()` verir.
- Başarısız script otomatik geri alınır, başarılı olan kalıcı — bölünmüş adımları tekrar çalıştırırken dikkat.
- Gövdeyi başka bileşene taşıma: `targetOcc.component.features.cutPasteBodies.add(ObjectCollection)` → çok gövde tek timeline öğesi; `body.moveToComponent(occ)` her gövde için ayrı öğe. Eskiz/feature taşınamaz.
- Açık (genişletilmiş) grubun çocukları `timeline.item(i)` üst satırda görünür → grup kurmadan önce tüm grupları `isCollapsed = True` yap, sonra indeksleri oku.
