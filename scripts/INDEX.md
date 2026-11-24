# Fusion script kütüphanesi — INDEX

Kullanım: bu klasörü `SCRIPT_LIB` olarak seçtiğin yere kopyala. Script'lerde yalnız `# --- AYAR ---` bloğunu değiştir.

Mod: R = salt okunur (`readOnly: true`) · R* = geçici doküman açar, modele dokunmaz · W* = diske yazar, modele dokunmaz · W = modeli değiştirir (onay + `ONAY` bayrağı)

| Dosya | Mod | Ne yapar | AYAR | Durum |
|---|---|---|---|---|

## Bilinen tuzaklar
- Fusion iç birimi cm / cm³ / radyan; rapor mm / mm³ / °.
- MCP script süresi ~60 sn; uzun taramaları parçala.
- `ThroughAll` "No target body" → mesafeli extent.
