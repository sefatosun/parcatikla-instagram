# ParçaTıkla — Instagram Görevi Kılavuzu (v2: her gün)

Bu dosya her gün çalışan görevin talimatıdır.
Görev sıfırdan başlayan bir oturumda çalışır; bu dosya dışında hiçbir şey hatırlamaz.

**Kural: Görev yalnızca önceden hazırlanmış dosyaları yayınlar. Dosya yoksa hiçbir şey üretmez ve yayınlamaz, raporlar.**
- Pazartesi, Çarşamba, Cuma: seslendirmeli çizgi video → Reels + hikaye (`takvim.json` → `videolar`)
- Salı, Perşembe, Cumartesi, Pazar: görsel → gönderi + hikaye (`takvim.json` → `gorseller`)

İçerikler sohbet oturumunda kullanıcıyla (Sefa Tosun) birlikte üretilir, çünkü seslendirme dosyası yalnızca
onun bilgisayarındaki tarayıcıyla indirilebiliyor (bu bulut ortamı ElevenLabs dosya sunucusuna erişemez).

Instagram: **parcatikla** — Windsor.ai connector `instagram`, account `17841404090218136`.
Fethiye Akü hesabına (`17841437637328807`) ASLA yayınlama.

## Depo düzeni

```
cizgi.py        çizgi video motoru + ikon kütüphanesi (IKON): kontrol(slug), uret(slug, klasor, ad)
sablon.py       şablon video: sahneleri takvim kaydındaki `sablon` verisinden kurar
videolar/       elle yazılmış videolar: videolar/<slug>.py (yoksa şablon kullanılır)
gorsel.py       görsel motoru: gönderi (1080x1350) + hikaye (1080x1920)
sesler/         seslendirmeler: sesler/<slug>.mp3 ([pause] sessizlikleri sahne sınırıdır)
takvim.json     videolar + gorseller (tarih, slug, caption, durum) + konu havuzu
assets/         logolar ve yazı tipi
gonderiler/     yayın dosyaları: gonderiler/YYYY-MM-DD/<tarih>_<slug>...
```

## Her günkü adımlar

1. **Depoyu hazırla.** `sefatosun/parcatikla-instagram`'ı push erişimiyle ekle (add_repo, access "push") ve verilen komutla klonla.
2. **Bugünü belirle** (Europe/Istanbul, saat aracından).
3. **Bugünün kaydını bul:** `takvim.json` içinde `tarih` = bugün olan kayıt; önce `videolar`, sonra `gorseller`.
   - Kayıt yoksa ya da `durum` `hazir` değilse: hiçbir şey yayınlama. "Bugün için hazır içerik yok" diye raporla ve bitir.
4. **Bugün zaten paylaşıldı mı?** Windsor `get_fields` → `get_data` (connector `instagram`, bu hesap) ile son 3 günün
   `timestamp`, `media_type`, `media_caption` alanlarını oku. Bugün tarihli bir gönderi ya da Reels varsa hiçbir şey yayınlama, raporla.
5. **Dosyaları doğrula** (`gonderiler/<tarih>/`):
   - Video günü: `<tarih>_<slug>.mp4` ve `<tarih>_<slug>_kapak.jpg`. `ffprobe` ile 1080x1920, 3–90 sn ve ses kanalı var mı bak.
   - Görsel günü: `<tarih>_<slug>_gonderi.jpg` (1080x1350) ve `<tarih>_<slug>_hikaye.jpg` (1080x1920).
   - Kapak ya da görsellere Read ile bak; boş, bozuk ya da yazısı taşmış ise yayınlama, raporla. Dosya eksikse yayınlama, raporla.
6. **Herkese açık adres:** `https://sefatosun.github.io/parcatikla-instagram/gonderiler/<tarih>/<dosya>`.
   Bu ortamdan `curl` ile doğrulanamayabilir; doğrudan yayınlamayı dene. Instagram dosyayı çekemezse yedek adres:
   `https://raw.githubusercontent.com/sefatosun/parcatikla-instagram/main/gonderiler/<tarih>/<dosya>`.
7. **Yayınla** (Windsor `execute_action`, connector `instagram`, account `17841404090218136`):
   - Video günü: `create_video_post` (`video_url`, `caption` = kayıttaki caption aynen, `cover_url` = kapak, `share_to_feed` = true),
     ardından `create_story` (`video_url` = aynı mp4).
   - Görsel günü: `create_image_post` (`image_url` = `_gonderi.jpg`, `caption` = kayıttaki caption aynen),
     ardından `create_story` (`image_url` = `_hikaye.jpg`).
   - Hata olursa bir kez tekrar dene; olmazsa diğerini yine de dene ve raporla. Aynı içeriği iki kez yayınlama.
8. **Kaydı güncelle:** `durum` = `yayinlandi`, `media_id` ekle; commit + push (mesaj `<tarih> <slug> yayinlandi`).
9. **Raporla** (Türkçe, kısa): konu, gönderi/Reels ve hikaye yayınlandı mı (media id), hata varsa ne.
   Takvimde `hazir` durumda kaç gelecek video ve kaç görsel kaldığını yaz; hazır içerik 7 günden az kaldıysa
   "yeni içerikleri hazırlamak için sohbet oturumu gerekiyor" diye belirt. Kapak ya da gönderi görselini SendUserFile ile ekle.

## İçerik kuralları (değişmez)

- Fiyat, indirim, kampanya, stok iddiası yazma. Caption'ı değiştirme; takvimdekini aynen kullan.
- Traktör grubu konu dışıdır.
- Rakip marka kötüleme yok; doğrulanmamış teknik iddia yok.

## Yeni içerik hazırlama (sohbet oturumunda, kullanıcıyla)

**Şablon video (hızlı yol):** takvim kaydına `sablon` yaz:
`{baslik, alt, ikon, kanca, bolumler:[{baslik, ikon, vurgu: kirmizi|yesil|turuncu, etiket, metin}], kapanis:{baslik, maddeler}}`.
Seslendirme bölüm sayısı = `len(bolumler) + 2` (giriş + bölümler + kapanış). İkon adları: `cizgi.IKON` anahtarları;
yeni ikon gerekiyorsa aynı tarzda (-100..100 koordinat, 'l' ana / 'a' turuncu / 'd' soluk) ekle.
**Elle video:** `videolar/<slug>.py` yaz (örnekler: `alternator.py`, `mars-basmiyor.py`, `kisin-klima.py`, `kizdirma-bujisi.py`).
**Görsel:** `gorseller` kaydı: `{tarih, slug, tur: kategori|ipucu|kontrol|mesaj, kicker, baslik, ikon, maddeler, tema, caption}`;
`python3 gorsel.py uret <slug>`; iki JPEG'e de Read ile bak.

### Video adımları

1. Konu: `takvim.json` → `konu_havuzu` (parcatikla.com kategorileri; traktör hariç). Sıradaki Pzt/Çar/Cum tarihine yaz.
2. Seslendirme metni: 5–6 bölüm, aralarında `[pause]`; ilk bölüm kanca, son bölüm "… Parça Tıkla nokta com'da."
   Sayıları yazıyla yaz. Toplam 30–45 sn.
3. Ses: ElevenLabs `creative_generate_speech`, voice `N2FBE4YTmkEcLbmsoKSy` (Ugur Kocaoglu), model `eleven_v4`,
   `generations_count` 1. Bir video yaklaşık 500–700 kredi harcar; önce kalan krediyi kullanıcıya sor.
   Dosya kullanıcının bilgisayarındaki Chrome ile indirilir (master_url'e git → İndirilenler → device_stage_files) ve
   `sesler/<slug>.mp3` olarak eklenir.
4. Sahneler: `videolar/<slug>.py` yaz (örnekler: `alternator.py`, `mars-basmiyor.py`, `kisin-klima.py`).
   Bölüm sayısı = `len(SAHNELER)`; her sahne `def sN(c,t,d)` (t: sahne içi saniye, d: sahne süresi).
   Stil: koyu zemin, beyaz el çizimi çizgi (`stroke`), turuncu vurgu (`ACC`), arıza kırmızı (`RED`), sağlıklı yeşil (`GRN`).
   İlk sahne başlık, ara sahneler `header(c,t,no,baslik)` + çizim + `caption(...)`, son sahne `kapanis(...)`.
5. `python3 cizgi.py kontrol <slug>` → karelere bak (taşma, çakışma, boş sahne olmamalı).
6. `python3 cizgi.py uret <slug> gonderiler/<tarih> <tarih>_<slug>` → mp4 + kapak.
7. Takvim kaydına `caption` yaz (ilk satır kanca, sonda soru, en fazla 6 hashtag en sonda), `durum` = `hazir`; commit + push.
