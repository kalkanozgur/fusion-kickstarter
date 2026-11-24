# Oturum logu (opsiyonel, hafif)

Yalnız `LOG_ROOT` tanımlıysa uygulanır. Amaç: token tasarrufu — log **oturum sonunda tek yazmayla**.

## Ne zaman
| Durum | Log |
|---|---|
| Fusion modeli, STEP, PC'deki dosya değişti | Evet |
| Yalnız okuma, soru-cevap, analiz, öneri | Hayır |
| Kullanıcı "logla" der | Evet |

## Oturum boyunca
- Log için diske yazma; satırları aklında tut. Bir satır = bir **görev** (adım değil).

## Oturum sonunda
1. Dosya: `LOG_ROOT/<slug>/YYYY-MM/YYYY-MM-DD_HHMM_<kisa-konu>.md` (yerel saat, küçük harf, tireli, Türkçe karakter yok). Projesiz oturum → `<slug>` = `general`.
2. Klasör bağlı değilse **bir kez** erişim iste. Red / araç yok → yazma; tek satır: "Log yazılamadı, istersen gönderirim."
3. Raporun son satırında log dosyasının adı. Toplam hedef: ≤ 3 ek istek.

## Format
```
# Oturum Logu — YYYY-MM-DD (HH:MM–HH:MM, <saat dilimi>)
Proje: <slug> · Cihaz: <deviceName>

| Saat | Görev | Sonuç | Değişen |
|---|---|---|---|

## Varsayımlar
- HH:MM — <varsayım> — sebep: <Atla / cevap yok / belirsiz>
(yoksa: "Yok.")
```
- "Değişen": parametre / timeline öğesi / dosya adları. Script metni yazılmaz. Gizli değer (şifre, token) asla.
- Devlog girdisi bu logu tekrar etmez; 3–5 satır özet yeter.
- Loglama sessiz; oturum içinde bahsetme.
