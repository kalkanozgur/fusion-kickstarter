# fusion-kickstarter

Donanım / CAD projeleri için Claude skill'i: proje başlangıcından Fusion 360 parametrik revizyona ve STEP çıktısına tek iş akışı.

English: [README.md](README.md)

| Mod | Ne yapar |
|---|---|
| A — Proje başlat | İngilizce adlı modüler iskelet (firmware / pcb / mechanical / software / research), README EN+TR, `CLAUDE.md`, `HANDOFF.md`, devlog, CHANGELOG, ADR, git (+ opsiyonel LFS) |
| B — Fusion parametrik | Fusion 360 MCP ile adım adım, onaylı model revizyonu: çalışma kopyası, timeline sağlığı, user parametreleri, geçici B-rep kontrolleri (hacim, çakışma, simetri), STEP çıktısı + geri import doğrulama, yeniden kullanılabilir script kütüphanesi |

Mod B, Mod A'nın kurduğu yapıya yazar (`mechanical/cad/<model>.md`, `mechanical/export/step/`, devlog, ADR, HANDOFF).

## Gereksinimler
- Bilgisayarına erişimi olan Claude (masaüstü uygulaması / Claude Code)
- Bağlı bir Fusion 360 MCP sunucusu (Mod B için)
- `git` (opsiyonel `git lfs`)

## Kurulum
**Claude uygulaması:** [Releases](../../releases)'tan `fusion-kickstarter.zip` indir → Ayarlar → Capabilities → Skills → Yükle.

**Claude Code:**
```bash
git clone https://github.com/kalkanozgur/fusion-kickstarter ~/.claude/skills/fusion-kickstarter
```

## İlk çalıştırma
Claude bir kez sorar:
| Ayar | Anlam |
|---|---|
| `ROOT` | Projelerin kök klasörü |
| `SCRIPT_LIB` | Ortak Fusion script kütüphanesinin yeri (`scripts/`'ten kopyalanır) |
| `LOG_ROOT` | Opsiyonel: oturum logları |

Tekrar sorulmasın istersen genel `CLAUDE.md`'ye / hafızaya yaz.

## Yapı
```
SKILL.md                      # yönlendirici + ortak kurallar + Mod A↔B eşlemesi
references/proje-iskelet.md   # Mod A şablonları
references/fusion-calisma.md  # Mod B kuralları
references/oturum-logu.md     # opsiyonel oturum logu
scripts/                      # Fusion script kütüphanesi (INDEX.md + genel/)
```

## Lisans
MIT, bkz. [LICENSE](LICENSE).
