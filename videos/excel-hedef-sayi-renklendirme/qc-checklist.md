# Kalite kontrol listesi

| # | Kontrol | Durum |
|---|---|---|
| 1 | Senaryo teknik olarak doğru mu? Menü/formül gerçek sürümle uyuşuyor mu? | ✅ Menü adları ve `=B3>$E$4` kayıttaki Türkçe Excel'den doğrulandı. ⚠️ Kayıttaki E3 "Karşılaştırma: Büyüktür" hücresi yalnızca etiket; formül onu okumuyor. Videoda E3'ü değiştirince operatör değişiyormuş gibi gösterilmeyecek. |
| 2 | İlk 3 saniyede konu ve fayda anlaşılıyor mu? | ✅ 0–3 sn: hedef 70→40 düşerken yeşiller artıyor + "Hedef: 70 → 40" etiketi |
| 3 | Seslendirme görüntüyle senkron mu? | ⏳ Ses yok: önizleme sessiz, altyazılar metne göre dağıtıldı. Ses gelince yeniden zamanlanacak |
| 4 | Yazım hatası, taşan metin, kırpılmış düğme? | ✅ 13 anlık görüntü + render kareleri incelendi; son kartta altyazı/logo çakışması giderildi |
| 5 | İki oran ayrı ayrı izlenebilir mi? | ✅ 9:16 ayrı kırpmalarla kuruldu; altyazı ve etiketler TikTok güvenli alanında |
| 6 | Gereksiz sahne, tekrar, uzun boşluk? | ✅ Her 3–6 sn'de görsel değişim |
| 7 | Telif/lisans/varlık kaynakları kayıtlı mı? | ✅ Kayıt kullanıcıya ait, kullanım teyit edildi (`sources-and-licenses.md`) |
| 8 | Başka kanalın markası (WEBKONU TV) çıktıda görünüyor mu? | ✅ Markalı aralıklar (0–1, 10–15, 56–61, 125–130, 149–151) kesimde hiç kullanılmadı |
| 9 | `npx hyperframes lint` / `check` / render 16:9 ve 9:16 | ✅ `check` iki projede ok (yalnızca beklenen "ses yok" uyarıları). Render: `renders/bilgidata-16x9.mp4` (1920×1080) ve `bilgidata-9x16.mp4` (1080×1920), 60 sn, 30 fps |
