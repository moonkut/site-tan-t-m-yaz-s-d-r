# Brief — Excel'de Hedef Sayıyı Değiştir, Hücre Renkleri Otomatik Güncellensin!

- **Durum:** Taslak. Storyboard onayı bekleniyor; render yapılmadı.
- **Öğrenme hedefi:** İzleyici, koşullu biçimlendirmede `=B3>$E$4` formülüyle bir hedef
  hücreye bağlı kural kurar; hedef sayıyı değiştirince renklerin kendiliğinden güncellendiğini görür.
- **Hedef kitle:** Temel/orta seviye Türkçe Excel kullanıcısı.
- **Tek ana sonuç:** Sabit sayı yerine hedef hücreye bağlı koşullu biçimlendirme.
- **Süre:** ~60 sn. **Formatlar:** 16:9 (1920×1080) ve 9:16 (1080×1920), 30 fps.
- **Görsel dil:** BilgiData mavi teknoloji kimliği (`.claude/skills/explainer-video/brands/bilgidata/`,
  taslak palet). Maskot kullanılmıyor: onaylı bir maskot varlığı yok.
- **Kaynak görüntü:** `excel-kosullu-bicimlendirme-hucre-renklerini-degistir.mp4`
  (2560×1440, 30 fps, 2:32, sesli). Gerçek Türkçe Excel arayüzü.

## Kaynak kaydın içeriği (saniye)

| Kaynak | İçerik | Kullanılabilir mi? |
|---|---|---|
| 0–1 | WEBKONU TV açılış kartı | ❌ Başka kanalın markası |
| 2–7 | Tablo + "Değere Göre Hücre Renklendirme!" etiketi | ⚠️ Gömülü etiket |
| 8–9, 16–17 | Sonuç önizlemesi | ✅ |
| 10–15 | "WEBKONU TV – Abone Ol" grafiği | ❌ |
| 18–55 | Sabit kural: B3:B16 seç → Koşullu Biçimlendirme → Hücre Vurgulama Kuralları → Büyüktür → 50 → yeşil | ✅ (gömülü kırmızı oklar var) |
| 56–61 | "WEBKONU TV – Abone Ol" grafiği | ❌ |
| 62–76 | Hedefi 70 yapınca sabit kural değişmiyor | ✅ |
| 77–116 | Dinamik kural: Yeni Kural → formül kullan → `=B3>$E$4` → Biçimlendir → Dolgu yeşil | ✅ (gömülü F4 tuşu ve oklar) |
| 117–124 | Hedef 65 → renkler anında güncelleniyor | ✅ Hook için ideal |
| 125–130 | "WEBKONU TV – Abone Ol" grafiği | ❌ |
| 131–148 | Notlar değişince renkler güncelleniyor | ✅ |
| 149–151 | WEBKONU TV kapanış kartı | ❌ |

## Üretime geçmeden önce gerekenler
1. **Kullanım hakkı (kritik):** Kayıt WEBKONU TV markalı, kurgulanmış bir video. BilgiData
   videosunda kullanılabilmesi için kaydın sahibinin izni (ya da senin kanalın olduğunun teyidi)
   gerekiyor. En iyisi: aynı işlemin grafik eklenmemiş ham OBS kaydı.
2. **Seslendirme:** Senin sesin (WAV/MP3) ya da onaylı bir TTS. Bu ortamda ücretsiz edge-tts
   sunucusu ağ politikasınca engelli; ücretli bir ses için API anahtarı yok.
3. **Motor:** HyperFrames henüz kurulu değil (`npx skills add heygen-com/hyperframes`).
   Node 22.23 ✅, FFmpeg ✅.
4. **Resmî BilgiData logosu** (şu an taslak/yer tutucu).
