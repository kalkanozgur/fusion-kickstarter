# Mod B — Fusion 360 MCP parametrik çalışma

Fusion MCP araçları: `fusion_mcp_read` (durum), `fusion_mcp_execute` (Python script), `fusion_mcp_update`. Araçlar ertelenmişse önce ToolSearch ile yükle.

## 1. Çalışma şekli
- Adım adım onay, seçenek kartı, "varsayma, sor": SKILL.md > Ortak kurallar. Hatırlat seçilirse: "2 dk sonra hatırlat" / "Atla" kartı.
- Kullanıcı "Fusion'a geçmeden konuşalım" derse script çalıştırma.
- Rapor dili: Türkçe, kısa, teknik, tablo ağırlıklı. Her mesajın sonuna okunur zaman damgası.
- Kullanıcı yöntem önerirse önce mevcut referans tasarımı (başka doküman) **salt okunur** incele, sonra uygula.
- Proje klasöründe önce `CLAUDE.md`, `HANDOFF.md`, `mechanical/cad/<model>.md` (yoksa `AGENTS.md` / `STATUS.md` / parametre dökümü) oku; hesap ve beyin fırtınası için Fusion'a bağlanma.

## 2. Adım 0 — Dosya
| Kontrol | Not |
|---|---|
| Aktif doküman adı, kayıtlı mı | Kaydedilmemiş değişiklik varsa (kamera/görünürlük olabilir) **kaydetmeden önce sor** |
| Timeline sağlığı | Kütüphane `02_timeline_saglik.py`; grup başlıkları sayılmaz, bastırılı öğeler ayrı listelenir |
| User parametre dökümü | `01_param_dokum.py`. `mechanical/cad/<model>.md` ile fark varsa **Fusion dosyası esas**; farkları tabloyla raporla |
| Kopya mı, bu dosya mı | Sor. Varsayılan: `08_saveas_kopya.py` (aynı klasör). Kaynağa yazma; kopyanın aktif olduğunu ve kaynağın değişmediğini doğrula |

## 3. Script kuralları
- Önce **§8 kütüphanesine** bak; script'i sıfırdan yazma.
- Script'leri kısa tut; **60 sn limit** → uzun taramaları parçalara böl.
- Salt okunur script'lerde `readOnly: true`.
- Fusion iç birimi **cm** (uzunluk), **cm³** (hacim), radyan (açı). Rapor mm / mm³ / °.
- Bir işlem timeline'ı bozarsa: undo / transaction'ı geri al, kullanıcıya bildir, iz kalmadığını doğrula.
- Alt bileşen öğesine `rollTo`: ilgili timeline grubunu `isCollapsed = False` yap → `timeline.item(i)` → iş bitince `timeline.moveToEnd()` → grubu tekrar kapat.
- Eskiz aşırı kısıt hatası: çakışan kısıtları (simetri + yatay, eşit + ölçü vb.) ayıkla. Çokgende `addScribedPolygon` + ofset ölçü yerine teğet + eşit kısıt.
- `ThroughAll` "No target body" verirse mesafeli extent kullan.
- Maliyet: plan sunarken script sayısını tahmin et; çok yüksekse elle yapılabilecek adımları öner.

## 4. Parametrik modelleme ilkeleri
- Yeni ölçü = **user parametresi** (İngilizce snake_case: `wall_t`, `clr_fit`), mümkünse türetilmiş ifade (`kenar/2 - pah`, `sl_erkek_d/2 + 2.5 mm`). Sabit değer kalırsa dokümanda "parametresiz" diye işaretle.
- Eskizler **tam kısıtlı**; ölçüler parametreye bağlı.
- Kırılgan öğeleri dokümana yaz: sayısal eskiz, fitted spline helis, B-rep kenar seçimi (fillet/chamfer) → upstream değişiklikte yeniden üretilmeli; seçim kuralını yaz (ör. "iki yüzü gönye düzlemi, normaller 60°, boy > 40 mm").
- Tekrarlı kesimlerde **takım gövdesi** yöntemi: tek takım → ayna / dairesel desen → hedef gövdelere tek Combine-Cut (keep tool), takım gövdeleri gizli. Kenar seçimli chamfer/fillet'e tercih edilir.
- Gövdeyi bölmek: kopya (CopyPaste) ∩ takım → yeni parça; orijinal − (takım + pay) → yuva.
- Geri dönülebilir değişikliği **bastır**, kalıcı vazgeçileni grup + parametreleriyle **sil**. Silmeden önce bağımlılık taraması (parametre, projeksiyon, referans).
- Timeline: adlandırılmış öğeler (`Onek_Islev_Sk` → `Onek_Islev`), mantıksal gruplar, iş bitince gruplar kapalı.
- Kullanıcının elle eklediği öğelere dokunmadan önce sor (bastır > sil).

## 5. Doğrulama (geçici B-rep, modele dokunmadan)
| Kontrol | Yöntem | Kütüphane |
|---|---|---|
| Hacim / yüz / kenar | `getPhysicalProperties(VeryHighCalculationAccuracy)`, `faces.count`, `edges.count` | `03_govde_rapor.py` |
| Çakışma | Geçici kopyalar ∩ → hacim **= 0** (ilgili tüm çiftler) | `04_cakisma.py` |
| Montaj / takma yolu | Hareket yönünde adım adım öteleme/döndürme + kesişim hacmi | `04_cakisma.py` (`YOL`) |
| Simetri / özdeşlik | Kopyayı döndür (±90°, 180°) → iki yönlü fark boolean = 0 | `05_simetri.py` |
| Et / duvar | Gövdeler arası min. mesafe (`measureManager.measureMinimumDistance`, assembly proxy ile) ≥ 2 mm | — |
| Fillet / delik | Eğrilik yarıçapı, çap, derinlik, konum → parametreyle birebir tablo | — |
| Parametre testi | Değeri değiştir → ölç → geri al | — |

## 6. STEP çıktısı
1. Klasör ve dosya adlarını onaylat. Varsayılan: `mechanical/export/step/<slug>_<parca>_rNN.step`.
2. `06_step_export.py`: model gövdelerine dokunmadan geçici B-rep kopyası → baskı yönüne dönüşüm + hizalama (dış yüz z = 0) → **geçici doküman** (DirectDesignType) → STEP → **kaydetmeden kapat** → kaynak dokümanı tekrar aktif et.
3. `07_step_dogrula.py`: geri import ile hacim (modelle aynı), bbox, z_min = 0, z=0 temas alanı; kritik çapları ayrıca ölç.
4. Raporla: hangi gövde aktarıldı, dönüşüm, boyut, hacim.

## 7. Kayıt ve dokümantasyon
- Fusion: **açıklamalı versiyon** (`doc.save('açıklama')`) — önce onay al.
- Model dokümanına (`mechanical/cad/<model>.md`) bölüm ekle (başlık: `# rNN — konu (tarih, Fusion: dosya adı)`):
  - Kaynak dosya / Save As zinciri, versiyon no
  - Parametre tablosu: Eski | Yeni | Not
  - Timeline öğeleri ve gruplar
  - Doğrulama tablosu (hacim, simetri, çakışma = 0, mesafeler)
  - Dosyalar: ad | kaynak/dönüşüm | boyut | hacim
  - Açık konular
- Revizyonlar zaman damgalı (`## Revizyon YYYY-MM-DD HH:MM — konu`); geçersizleşen revizyona "yerini … aldı" ekle; çözülen açık konunun üstünü çiz.
- Devlog'a 3–5 satır özet, gerekiyorsa CHANGELOG (`cad(mech): …`), pahalı karar → ADR, `HANDOFF.md` güncelle (SKILL.md > Oturum sonu).
- Oturum logu yalnız `LOG_ROOT` tanımlıysa: `references/oturum-logu.md` (oturum sonunda tek yazma).

## 8. Script kütüphanesi
Konum: `SCRIPT_LIB` (SKILL.md > Ayarlar) → `INDEX.md` (dizin + bilinen tuzaklar), `genel/` (yeniden kullanılabilir). Projeye özel script'ler projede: `mechanical/cad/scripts/`.
İlk kurulum: `SCRIPT_LIB` boşsa bu skill'in `scripts/` klasörünü oraya kopyala (skill klasörü salt okunur olabilir; kütüphaneyi orada büyütme).
Erişim: yerel ajan dosyayı doğrudan okur; bulut oturumu `device_stage_files` / `device_commit_files` ile.

**Script gerektiğinde sıra:**
1. `INDEX.md`'yi oku (yalnız dizin; tüm dosyaları okuma). Uygun script varsa yalnız onu oku, **yalnız `# --- AYAR ---` bloğunu** değiştirip çalıştır. Kodu yeniden yazma.
2. Yoksa yeni script yaz:
   - Yeniden kullanılabilir hali ucuzsa (gövde adı, yol, dönüşüm, eşik AYAR bloğuna çıkarılabiliyor; ek iş ≤ ~%30) → `genel/NN_<islev>.py`.
   - Çok spesifikse ya da genelleştirmek pahalıysa → yine de kaydet: `<proje>/mechanical/cad/scripts/YYYY-MM-DD_<konu>.py` (INDEX'e eklenmez).
3. Çalıştı ise kaydet ve `INDEX.md`'ye tek satır ekle: dosya | mod | ne yapar | AYAR | durum (✅ doküman + versiyon + tarih).
4. Başarısız ya da denenmemiş script kaydedilecekse `⚠ test edilmedi` işaretle; kütüphanedeki bir script düzeltildiyse dosyayı güncelle, durumu yenile.
5. Kütüphaneye erişim yoksa: script'i yaz ve çalıştır, kaydetmeyi `HANDOFF.md` > Sıradaki adımlar'a `bekleyen` olarak yaz.

**Script dosya formatı:**
- Başlık künyesi: `# NN_ad.py — amaç` / `# Mod: R | R* | W* | W · Süre · Kaynak (oturum/tarih)` / `# Çıktı: …`.
- `# --- AYAR ---` … `# ------------` bloğu en üstte; geri kalan kod AYAR dışında sabit değer içermez.
- Tek dosya, kendi başına çalışır (`def run(_context: str)`); çıktı `|` ile ayrılmış satırlar.
- Mod: R = `readOnly: true`; R* = geçici doküman açar, modele/dosyaya dokunmaz; W* = diske yazar, modele dokunmaz (onay); W = modeli değiştirir (onay + `ONAY` bayrağı).