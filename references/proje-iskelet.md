# Mod A — Proje başlat

Yeni bir projeyi tek seferde, tutarlı bir iskeletle başlatır: klasör yapısı (İngilizce adlar), README (EN + TR), kurallar (CLAUDE.md), araçlar arası devir (HANDOFF.md), gelişim takibi (devlog, CHANGELOG, ADR), git.

## 0. Ön koşul
- Hedef kök: `<ROOT>\<slug>` (`ROOT` → SKILL.md > Ayarlar). Oturumda daha önce belirtilmediyse adım 1'de sor; yol ayracını ve komutları işletim sistemine göre uyarla (aşağıdaki PowerShell örnekleri Windows içindir).
- PC erişimi yoksa (device bridge / shell yok) dur, kullanıcıya masaüstü uygulamasından bağlanmasını söyle.
- `<ROOT>` bağlı klasör değilse erişim iste (tek sefer).

## 1. Bilgi toplama (AskUserQuestion kartlarıyla)
Tek çağrıda sor:
1. **Modüller** (multiSelect): `firmware`, `pcb`, `mechanical`, `software`, `research`
2. **Hedef platform** (firmware seçildiyse): ESP32 (PlatformIO) / ESP32 (ESP-IDF) / STM32 (CubeIDE/PlatformIO) / ESPHome
3. **Git LFS** (pcb veya mechanical seçildiyse): Evet (STEP/STL/3MF/f3d LFS'e) / Hayır (binary olarak işaretle)

Düz metinle sor (kart gerekmez): proje adı + 1–2 cümle amaç. `<ROOT>` henüz bilinmiyorsa onu da sor (bir kez; aynı oturumda tekrar sorma).
- `slug`: küçük harf, kebab-case, Türkçe karakter yok, **İngilizce** (ör. `filament-dryer`).
- Klasör zaten varsa **üzerine yazma**; dur ve kullanıcıya sor.

## 2. Klasör yapısı (tüm klasör ve dosya adları İngilizce)

### Ortak (her projede)
```
<slug>/
├─ README.md            # English
├─ README.tr.md         # Türkçe
├─ CLAUDE.md            # proje kuralları (tek kaynak)
├─ HANDOFF.md           # araçlar arası devir (son durum, sıradaki adımlar)
├─ GEMINI.md            # Gemini CLI yönlendirmesi -> CLAUDE.md + HANDOFF.md
├─ AGENTS.md            # OpenCode vb. yönlendirmesi -> CLAUDE.md + HANDOFF.md
├─ CHANGELOG.md
├─ TODO.md
├─ .gitignore
├─ .gitattributes
└─ docs/
   ├─ requirements.md
   ├─ devlog/<YYYY-MM>.md
   ├─ decisions/ADR-0001-project-kickoff.md
   └─ reference/        # datasheet, appnote, PDF
```

### Modül klasörleri (yalnızca seçilenler)
| Modül | Klasörler |
|---|---|
| firmware | `firmware/src`, `firmware/include`, `firmware/lib`, `firmware/test`, `docs/pinmap.md` |
| pcb | `hardware/pcb/` (KiCad projesi), `hardware/pcb/fab/` (rev bazlı gerber/BOM/CPL), `hardware/bom/`, `hardware/sim/` |
| mechanical | `mechanical/cad/` (f3d/ipt yerel kopyalar + `<model>.md` model dokümanları), `mechanical/cad/scripts/` (projeye özel Fusion script'leri), `mechanical/export/step`, `mechanical/export/stl`, `mechanical/print/3mf`, `mechanical/print/profiles` |
| software | `software/src`, `software/scripts`, `software/config`, `software/tests` |
| research | `research/notes`, `research/experiments`, `research/measurements`, `research/sources` |

Modül kesişimleri:
- firmware + pcb → `docs/pinmap.md` **tek doğruluk kaynağı**; şematik net isimleri ile `pins.h` aynı adları kullanır.
- pcb + mechanical → `docs/interface.md` (PCB dış ölçü, delik koordinatları, konnektör yerleri, mm).
- pcb seçildiyse hesaplar → `docs/calculations.md`.

### Oluşturma (PowerShell, device shell)
```powershell
$root = Join-Path "<ROOT>" "<slug>"
if (Test-Path $root) { throw "Klasör zaten var: $root" }
$dirs = @("docs\devlog","docs\decisions","docs\reference") + $moduleDirs
$dirs | ForEach-Object { New-Item -ItemType Directory -Force -Path (Join-Path $root $_) | Out-Null }
# Boş klasörlerin git'te kalması için
Get-ChildItem $root -Recurse -Directory | Where-Object { -not (Get-ChildItem $_.FullName) } |
  ForEach-Object { New-Item -ItemType File -Path (Join-Path $_.FullName ".gitkeep") | Out-Null }
```
Shell yoksa: dosyaları workspace'te üret, bridge ile yaz. Dosyaları UTF-8 yaz (Türkçe içerikler için).

## 3. Dosya içerikleri

### README.md (English)
```markdown
# <Project Name>
<purpose, 1-2 sentences>

Türkçe: [README.tr.md](README.tr.md)

| Field | Value |
|---|---|
| Status | Idea / Design / Prototype / Test / Done |
| Modules | <list> |
| Started | <YYYY-MM-DD> |

## Folder structure
<tree>

## Quick start
<build/flash/print steps - to be filled in later>

## AI agent handoff
See `HANDOFF.md` for current state and next steps. Rules live in `CLAUDE.md`.
```

### README.tr.md (Türkçe)
README.md'nin birebir Türkçe karşılığı (başlık, amaç, tablo: Alan/Değer, Durum: Fikir / Tasarım / Prototip / Test / Tamam, Klasör yapısı, Hızlı başlangıç, "Yapay zeka ajanı devri" bölümü). Üstte: `English: [README.md](README.md)`. Klasör ağacı İngilizce adlarla aynen kalır. İki README'yi senkron tut: birini değiştiren diğerini de günceller.

### CLAUDE.md (kurallar)
Seçilen modüllere göre ilgili bölümleri ekle, gerisini çıkar.
```markdown
# Proje kuralları — <Proje Adı>

## Genel
- Dil: doküman Türkçe; README İngilizce + Türkçe (README.md / README.tr.md). Kodda İngilizce tanımlayıcı + Türkçe yorum serbest.
- Klasör ve dosya adları İngilizce.
- Birimler SI; mekanik ölçüler mm, toleranslar ± ile yazılır.
- Tarih formatı ISO: YYYY-MM-DD.
- Dosya adları: küçük harf, kebab-case, Türkçe karakter ve boşluk yok.
- Orijinal dosyanın üzerine yazma; revizyonla yeni dosya üret.
- Her anlamlı değişiklikten sonra: devlog girdisi + gerekiyorsa CHANGELOG.
- Mimari/parça/protokol seçimi gibi geri dönüşü pahalı kararlar → docs/decisions/ADR-XXXX.

## Handoff
- Oturum sonunda veya "token azalıyor" denince `HANDOFF.md`'yi güncelle (durum, açık sorun, sıradaki 3 adım, dokunma listesi).
- Başka bir araçtan (Gemini/OpenCode) gelen çıktıyı uygulamadan önce mevcut kodla çelişkileri kontrol et.

## Sürümleme
- Firmware: SemVer (vMAJOR.MINOR.PATCH), git tag.
- PCB: harf revizyon (rA, rB…); fab çıktıları hardware/pcb/fab/rA/ altında.
- Mekanik: parça başına rNN (ör. <slug>_cover_r03.step); STEP/STL export adında rev zorunlu.

## Firmware
- Pin tanımları yalnızca include/pins.h; kaynağı docs/pinmap.md.
- Gizli bilgiler (Wi-Fi, token) include/secrets.h → git dışı; secrets.example.h takipte.
- Bloklayan delay yok; FreeRTOS task/timer veya millis tabanlı.

## PCB
- Net isimleri pinmap ile birebir.
- Her rev için: gerber zip, BOM (CSV), CPL, şematik PDF → fab/rX/.
- Akım/gerilim hesapları docs/calculations.md'de formül + değerle.

## Mekanik / 3D baskı
- Fusion parametreleri adlandırılmış, İngilizce snake_case (ör. wall_t, clr_fit); sabit sayı yok. Fusion çalışma kuralları: fusion-mcp-parametrik skill'i, Mod B.
- Model başına doküman: mechanical/cad/<model>.md (parametre tablosu, timeline grupları, doğrulama, revizyonlar).
- STEP adı: <slug>_<parca>_rNN.step → mechanical/export/step/.
- Baskı ayarı değişirse print/profiles altına profil + not (malzeme, nozzle, katman, sıcaklık).

## Ar-Ge
- Ölçümler: research/measurements/YYYY-MM-DD_<topic>.csv + aynı adla .md (düzenek, cihaz, koşullar).
- Deney: hipotez → düzenek → sonuç → karar.

## Commit mesajları
Conventional Commits, kapsam = modül:
feat(fw): …  fix(pcb): …  cad(mech): …  exp(research): …  docs: …  chore: …
```

### HANDOFF.md
```markdown
# HANDOFF — <Proje Adı>
**Güncelleme:** <YYYY-MM-DD HH:MM> · **Güncelleyen:** Claude Code | Gemini | OpenCode

## Durum (1-2 cümle)
Proje başlatıldı, iskelet hazır.

## Son yapılanlar
- Proje iskeleti oluşturuldu

## Açık sorun / blokaj
- Yok

## Sıradaki adımlar (sırayla)
1. docs/requirements.md doldur
2. <...>

## Dokunma
- (yok)

## Kritik dosyalar
- `CLAUDE.md` — kurallar
- `docs/requirements.md` — gereksinimler

## Doğrulama
- Derle/çalıştır: <komut>

## Kısıtlar / kararlar
- <donanım limiti, pin, gerilim, tolerans, kütüphane sürümü>

---
## Geri dönüş (Claude Code'a döndüğünde)
> HANDOFF.md'yi oku. Aşağıdaki çıktı <Gemini/OpenCode>'den geldi. Uygulamadan önce mevcut kodla çelişkileri kontrol et, sonra uygula, devlog'a ekle, HANDOFF.md'yi güncelle.
```

### GEMINI.md ve AGENTS.md (aynı içerik)
Symlink kullanma (Windows'ta admin gerekir); düz metin yönlendirme:
```markdown
# <Proje Adı> — ajan yönlendirmesi
Bu repoda çalışmaya başlamadan önce sırayla oku:
1. `CLAUDE.md` — proje kuralları ve mimari (tek kaynak, burada tekrar etme)
2. `HANDOFF.md` — son durum, açık sorun, sıradaki adımlar, "Dokunma" listesi

Kurallar:
- Eksik bilgi varsa varsayma, sor.
- Oturum sonunda (veya bağlam dolmadan) `HANDOFF.md`'yi güncelle ve devlog'a ekle.
- "Dokunma" listesindeki dosyaları değiştirme.
```

### CHANGELOG.md
```markdown
# Changelog
Format: Keep a Changelog. Sürümleme: CLAUDE.md > Sürümleme.

## [Unreleased]
### Eklendi
- Proje iskeleti
```

### docs/devlog/<YYYY-MM>.md
Aylık dosya, en yeni girdi altta. Girdi şablonu:
```markdown
## YYYY-MM-DD — <kısa başlık>
- **Yapılan:** …
- **Karar:** … (varsa ADR linki)
- **Sorun/Açık:** …
- **Sonraki adım:** …
```
İlk girdi: "Proje başlatıldı" + amaç + seçilen modüller.

### docs/decisions/ADR-0001-project-kickoff.md
```markdown
# ADR-0001: Proje başlangıcı
- Tarih: YYYY-MM-DD
- Durum: Kabul
## Bağlam
<amaç, kısıtlar>
## Karar
<seçilen modüller, platform, araçlar>
## Sonuçlar
<artı/eksi, açık riskler>
```

### docs/requirements.md
Başlıklar: Amaç · Fonksiyonel gereksinimler · Elektriksel (besleme, akım bütçesi) · Mekanik (ölçü zarfı, montaj) · Çevre (sıcaklık, nem) · Kabul kriterleri. Kullanıcının verdiği bilgiyi yaz, boşları `TBD` bırak.

### TODO.md
```markdown
# TODO
## Şimdi
- [ ] docs/requirements.md doldur
## Sonra
## Fikirler
```

## 4. Git

### .gitignore (seçilen modüllerin bloklarını birleştir)
```gitignore
# common
Thumbs.db
desktop.ini
~$*
*.tmp
*.bak
.env
_handoff_pack.md

# firmware
.pio/
build/
managed_components/
sdkconfig.old
**/secrets.h
.vscode/c_cpp_properties.json
.vscode/launch.json

# pcb (KiCad)
*-backups/
*.kicad_prl
fp-info-cache
*.lck
_autosave-*

# mechanical
*.gcode
*.bgcode

# software
__pycache__/
*.pyc
.venv/
secrets.yaml
```

### .gitattributes
```gitattributes
* text=auto
*.step binary
*.stp binary
*.stl binary
*.3mf binary
*.f3d binary
*.ipt binary
*.pdf binary
```
LFS seçildiyse: `git lfs install` → `git lfs track "*.step" "*.stp" "*.stl" "*.3mf" "*.f3d" "*.ipt"` (bu, satırları LFS'e çevirir). `git lfs` yoksa kullanıcıya bildir, binary işaretlemeyle devam et.

### Başlatma
```powershell
cd $root
git init -b main
git add -A
git commit -m "chore: project skeleton"
```
`git` bulunamazsa: iskeleti tamamla, git adımını atla, kullanıcıya bildir.

## 5. Loglama ayrımı
| Katman | Nerede | Ne zaman |
|---|---|---|
| Proje gelişimi | `docs/devlog/YYYY-MM.md` | Her anlamlı ilerleme/karar |
| Araçlar arası devir | `HANDOFF.md` | Oturum sonu / token azalınca (üzerine yazılır, geçmiş tutmaz) |
| Sürüm notu | `CHANGELOG.md` | Sürüm/rev çıkınca veya kullanıcıya görünen değişiklik |
| Kararlar | `docs/decisions/ADR-*` | Pahalı/geri dönüşü zor karar |
| Claude oturum logu | Yalnızca `LOG_ROOT` tanımlıysa: `LOG_ROOT/<slug>/YYYY-MM/` | Oturum sonunda, `references/oturum-logu.md` kurallarıyla. Tanımlı değilse atla. |

Oturum logunda proje adı olarak **aynı slug** kullanılır; devlog girdisi oturum logunu tekrar etmez, 3–5 satır özet yazılır.

## 6. Bitiş
- Oluşan ağacı göster (`tree /F` veya `Get-ChildItem -Recurse`).
- Kısa özet: yol, modüller, git durumu (commit hash), LFS durumu.
- Tek sonraki adım öner: `docs/requirements.md` doldurmak.

## Sonradan modül ekleme
Kullanıcı mevcut projeye modül eklemek isterse: aynı tabloya göre yalnızca eksik klasörleri, CLAUDE.md bölümünü ve .gitignore bloğunu ekle; devlog'a girdi yaz; `chore: add <module> module` commit'i at. Mevcut dosyaların üzerine yazma.

## Eski (Türkçe adlı) projeler
`gereksinimler.md`, `kararlar/`, `referans/`, `mekanik/`, `yazilim/`, `arge/` gibi eski adlarla kurulmuş projelerde **yeniden adlandırma yapma**; mevcut adları kullan. Yeniden adlandırma ancak kullanıcı isterse, ayrı bir commit olarak yapılır (git mv). Eski projeye handoff eklemek için yalnızca HANDOFF.md, GEMINI.md, AGENTS.md, CLAUDE.md'ye Handoff bölümü ve README.tr.md eksikse onları ekle.