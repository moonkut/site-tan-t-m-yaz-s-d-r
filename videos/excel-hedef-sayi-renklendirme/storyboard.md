# Storyboard — taslak v1 (30 fps, ~60 sn)

"Kaynak" sütunu yüklenen kayıttaki saniyedir. WEBKONU TV grafiği olan aralıklar (0–1, 10–15,
56–61, 125–130, 149–151) **hiç kullanılmaz**. Gömülü kırmızı oklar ve F4 tuş grafiği ham kayıt
gelirse BilgiData stilinde yeniden çizilir; gelmezse aşağıdaki MG katmanı onların üstünü kapatır.

| # | Zaman (kare) | Seslendirme | Görüntü türü | Kaynak | Ekran metni | Hareket / geçiş | Doğruluk kontrolü |
|---|---|---|---|---|---|---|---|
| 1 | 0–3 sn (0–90) | Hedef sayıyı değiştirin; renkler kendiliğinden güncellensin. | Gerçek ekran | 119–123 | **Hedef: 65** | E4'e hızlı push-in, renkler değişince kesme | E4 değişince renklerin anında değiştiği görülüyor |
| 2 | 3–8 sn (90–240) | Bu kuralı Excel'de bir kez kurarsınız, gerisini Excel halleder. | Motion graphic | 16–17 (bulanık arka plan) | **Bir kez kur, hep güncel kalsın** | Mavi panel soldan kayar, tabloya hafif blur | — |
| 3 | 8–15 sn (240–450) | Kolay yol… elli yazmak. Ama bu sabit… hiçbir şey değişmiyor. | Gerçek ekran + MG | 40–47 (1.5×), 65–72 (1.5×) | **Sabit 50** → **70 yaptık, değişmedi ✗** | Kesme; "50" kutusu kırmızı çerçeve, ✗ işareti | Kayıtta hedef 70 olunca renkler gerçekten değişmiyor ✅ |
| 4 | 15–20 sn (450–600) | Not sütununu B3'ten başlayarak seçin. Koşullu Biçimlendirme'den Yeni Kural'a girin. | Gerçek ekran | 77–85 (1.6×) | **B3:B16** · **Giriş › Koşullu Biçimlendirme › Yeni Kural** | Seçim alanına vurgu çerçevesi; menüye zoom | Seçim B3'ten başlamalı (etkin hücre B3) |
| 5 | 20–26 sn (600–780) | "…formül kullan" seçeneğini seçin. | Gerçek ekran | 86–92 | **Formül kullan** | Diyalog listesine zoom, seçili satıra mavi vurgu | Seçenek adı kayıttaki Türkçe arayüzle aynı ✅ |
| 6 | 26–36 sn (780–1080) | Formül: eşittir B3, büyüktür, E4. B3 dolarsız… E4'te dolar işaretleri… | Gerçek ekran + kavramsal MG | 99–104 | `=B3>$E$4` · **B3 → satır satır kayar** · **$E$4 → hep hedef hücre** | Formül kutusuna yakın plan; B3 ve $E$4 için iki etiket sırayla gelir; B3→B4→B5 ok animasyonu | Kayıtta formül `=B3>$E$4` ✅ |
| 7 | 36–45 sn (1080–1350) | Biçimlendir'e basın, Dolgu sekmesinden yeşili seçin ve iki kez Tamam deyin. | Gerçek ekran | 109–116 (1.2×) | **Biçimlendir › Dolgu › Yeşil** | Düğmeye tıklama halkası; renk paletine zoom | "Tamam" iki kez: Hücreleri Biçimlendir + Yeni Kural |
| 8 | 45–55 sn (1350–1650) | Şimdi hedefi altmış beş yapın… Bir notu değiştirseniz de kural kendini yeniler. | Gerçek ekran (kanıt) | 117–124, 131–140 (2×) | **50 → 65** · **Not değişti → renk değişti** | Önce/sonra bölünmüş ekran (yalnızca 16:9), sonra not değişimi | Eşik "büyüktür": 65'e eşit olan boyanmaz; ekranda >65 yazılır |
| 9 | 55–60 sn (1650–1800) | Tek formül, hep güncel tablo. Kendi listenizde hemen deneyin. | Motion graphic | — | `=B3>$E$4` · BilgiData logosu | Formül kartı ortada büyür, logo sağ alttan gelir; sessiz kuyruk 0.5 sn | — |

Her 3–6 sn'de anlamlı bir görsel değişim var; açılışta 5 sn logo animasyonu yok.

## Kadraj notları

| # | 16:9 (1920×1080) | 9:16 (1080×1920) |
|---|---|---|
| 1 | Tablo + E4 tam bağlam, son 1 sn E4'e %140 zoom | Üst bant: "Hedef: 65"; orta: A2:E16 kırpması (kaynakta ~0–1150 px genişlik) |
| 2 | Sol panel başlık, sağda bulanık tablo | Başlık üstte, bulanık tablo altta |
| 3 | Büyük diyaloğu + Not sütunu | Diyalog ve Not sütunu ayrı iki kırpma, alt alta |
| 4 | Şerit (ribbon) menüsü görünür | Önce Not sütunu kırpması, sonra menü bölgesi kırpması (tam şerit sığmaz) |
| 5 | Diyalog %120 | Diyalog tam genişlik, üstte "Formül kullan" etiketi |
| 6 | Diyalog + E4 hücresi birlikte | Formül kutusu üstte büyütülmüş; altta B3/$E$4 açıklama kartları |
| 7 | Hücreleri Biçimlendir diyaloğu | Renk paleti kırpması |
| 8 | Önce/sonra yan yana | Tek kare: Not sütunu + E4, üst bantta "50 → 65" |
| 9 | Formül kartı + logo | Formül kartı ortada, logo altta güvenli alanın üstünde |

9:16'da alt ~%15 ve üst ~%10 platform arayüzü için boş bırakılır; altyazı orta-alt bölgede.

## Ses
- Seslendirme önde; müzik düşük ve konuşma sırasında kısılır (ducking). Kaynak kaydın sesi
  kullanılmaz.
- Efektler yalnızca 3 yerde: sahne 3'teki ✗, sahne 6'daki formül kartı, sahne 8'deki renk değişimi.
