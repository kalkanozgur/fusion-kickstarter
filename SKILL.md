---
name: fusion-mcp-parametrik
description: Donanım/CAD projesini baştan sona yönetir — yeni proje iskeleti (README EN+TR, CLAUDE.md, HANDOFF, devlog, ADR, git) ve Fusion 360 MCP ile parametrik model revizyonu, doğrulama, STEP çıktısı. Yeni proje başlatırken veya Fusion modeli üzerinde çalışırken kullan.
---

# Fusion MCP Parametrik — proje + model iş akışı

İki mod, tek proje yapısı. Mod A'nın kurduğu klasörler, Mod B'nin çıktılarının nereye gideceğini belirler.

| Mod | Tetik | Rehber |
|---|---|---|
| **A — Proje başlat** | "yeni proje", "proje başlat", modül ekleme, eski projeye handoff ekleme | `references/proje-iskelet.md` |
| **B — Fusion parametrik** | Fusion modeli revizyonu, doğrulama, STEP/STL çıktısı, script kütüphanesi | `references/fusion-calisma.md` |
| Oturum logu (opsiyonel) | Model/dosya değiştiren oturum sonu, `LOG_ROOT` tanımlıysa | `references/oturum-logu.md` |

Yalnız ilgili rehberi oku; hepsini birden yükleme.

## Ayarlar (ilk kullanımda sor, oturum boyunca tekrar sorma)
| Ad | Anlam | Örnek |
|---|---|---|
| `ROOT` | Projelerin kök klasörü | `C:\Users\<ad>\Projects`, `~/projects` |
| `SCRIPT_LIB` | Projeler arası Fusion script kütüphanesi. Boşsa bu skill'in `scripts/` klasörünü buraya kopyala | `C:\Users\<ad>\Documents\fusion-scripts` |
| `LOG_ROOT` | (Opsiyonel) Claude oturum logları. Boşsa oturum logu yok, yalnız proje devlog'u | `C:\Users\<ad>\Documents\Claude\Logs` |

Kullanıcı bunları CLAUDE.md / hafıza / proje talimatında verdiyse oradan al.

## Ortak kurallar
- **Varsayma, sor.** Karar soruları seçenek kartıyla (AskUserQuestion): başlık `[Konu] kısa soru`, 3 gerçek seçenek + 4. `Hatırlat / Atla`. Atla / cevapsız → varsayımı sonraki mesajda açıkça yaz, devlog'a (ve varsa oturum loguna) `Varsayımlar` olarak ekle.
- **Adım adım:** her adım sonunda kısa tablolu rapor → onay → sonraki adım. Onaysız yazma/değiştirme yok.
- Klasör/dosya adları İngilizce, kebab-case, Türkçe karakter yok; doküman Türkçe; README EN + TR.
- Birimler SI; mekanik mm, açı °, toleranslar ±. Tarih ISO `YYYY-MM-DD`.
- Orijinalin üzerine yazma: Fusion'da kopya dosya, diskte revizyonlu yeni dosya.
- PC erişimi (device bridge / shell / Fusion MCP) yoksa dur; kullanıcıya masaüstü uygulamasından bağlanmasını söyle.

## Mod A ↔ Mod B bağlantısı
| Mod B çıktısı | Proje içindeki yeri |
|---|---|
| Model dokümanı (parametre tablosu, timeline, doğrulama, revizyonlar) | `mechanical/cad/<model>.md` |
| Projeye özel Fusion script'leri | `mechanical/cad/scripts/YYYY-MM-DD_<konu>.py` |
| Genel (yeniden kullanılabilir) script'ler | `SCRIPT_LIB/genel/` + `SCRIPT_LIB/INDEX.md` |
| STEP | `mechanical/export/step/<slug>_<parca>_rNN.step` |
| STL / 3MF | `mechanical/export/stl/`, `mechanical/print/3mf/` |
| İlerleme özeti (3–5 satır) | `docs/devlog/YYYY-MM.md` |
| Pahalı tasarım kararı (malzeme, montaj yöntemi, bölme) | `docs/decisions/ADR-XXXX-<konu>.md` |
| Sürüm notu | `CHANGELOG.md` → `cad(mech): …` |
| Oturum sonu devir | `HANDOFF.md` |

Proje Mod A ile kurulmamışsa (eski/yabancı yapı): mevcut adları kullan, yeniden adlandırma yapma; yukarıdaki yerlerin karşılığını kullanıcıya bir kez sor.

## Oturum sonu (model/dosya değiştiyse)
1. `mechanical/cad/<model>.md` revizyon bölümü (Mod B §7).
2. Devlog girdisi + gerekiyorsa CHANGELOG.
3. `HANDOFF.md` güncelle (durum, açık sorun, sıradaki 3 adım, dokunma listesi).
4. `LOG_ROOT` varsa oturum logu (tek yazma).
5. Kullanıcı onaylarsa commit: `cad(mech): <özet>`.
