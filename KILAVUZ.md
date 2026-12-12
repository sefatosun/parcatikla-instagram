# ParçaTıkla — Instagram Görevi Kılavuzu (v1)

Bu dosya Pazartesi, Çarşamba ve Cuma günleri çalışan görevin talimatıdır.
Görev sıfırdan başlayan bir oturumda çalışır; bu dosya dışında hiçbir şey hatırlamaz.

**Kural: Görev yalnızca önceden hazırlanmış videoyu yayınlar. Video yoksa hiçbir şey üretmez ve yayınlamaz, raporlar.**
Videolar sohbet oturumunda kullanıcıyla (Sefa Tosun) birlikte üretilir, çünkü seslendirme dosyası yalnızca
onun bilgisayarındaki tarayıcıyla indirilebiliyor (bu bulut ortamı ElevenLabs dosya sunucusuna erişemez).

Instagram: **parcatikla** — Windsor.ai connector `instagram`, account `17841404090218136`.
Fethiye Akü hesabına (`17841437637328807`) ASLA yayınlama.

## Depo düzeni

```
cizgi.py        çizgi video motoru (pycairo): kontrol(slug), uret(slug, klasor, ad)
videolar/       her video bir modül: videolar/<slug>.py (SAHNELER listesi)
sesler/         seslendirmeler: sesler/<slug>.mp3 ([pause] sessizlikleri sahne sınırıdır)
takvim.json     videolar (tarih, slug, caption, durum) + konu havuzu
assets/         logolar (logo-beyaz.png, logo-renkli.png) ve yazı tipi
gonderiler/     yayın dosyaları: gonderiler/YYYY-MM-DD/<tarih>_<slug>.mp4 ve _kapak.jpg
```

## Yayın günü adımları

1. **Depoyu hazırla.** `sefatosun/parcatikla-instagram`'ı push erişimiyle ekle (add_repo, access "push") ve verilen komutla klonla.
2. **Bugünü belirle** (Europe/Istanbul, saat aracından).
3. **Bugünün kaydını bul:** `takvim.json` → `videolar` içinde `tarih` = bugün olan kayıt.
   - Kayıt yoksa ya da `durum` `hazir` değilse: hiçbir şey yayınlama. "Bugün için hazır video yok" diye raporla ve bitir.
   - `gonderiler/<tarih>/<tarih>_<slug>.mp4` ve `_kapak.jpg` dosyaları yoksa: yayınlama, raporla.
4. **Bugün zaten paylaşıldı mı?** Windsor `get_fields` → `get_data` (connector `instagram`, bu hesap) ile son 3 günün
   `timestamp`, `media_type`, `media_caption` alanlarını oku. Bugün tarihli bir Reels varsa hiçbir şey yayınlama, raporla.
5. **Dosyayı doğrula:** `ffprobe` ile video 1080x1920, 3–90 sn ve ses kanalı var mı bak. Kapak JPEG'ine Read ile bak;
   boş ya da bozuksa yayınlama, raporla.
6. **Herkese açık adres:** `https://sefatosun.github.io/parcatikla-instagram/gonderiler/<tarih>/<dosya>`.
   Bu ortamdan `curl` ile doğrulanamayabilir; doğrudan yayınlamayı dene. Instagram videoyu çekemezse yedek adres:
   `https://raw.githubusercontent.com/sefatosun/parcatikla-instagram/main/gonderiler/<tarih>/<dosya>`.
7. **Yayınla** (Windsor `execute_action`, connector `instagram`, account `17841404090218136`):
   - `create_video_post`: `video_url`, `caption` = kayıttaki caption (aynen), `cover_url` = kapak adresi, `share_to_feed` = true.
   - `create_story`: `video_url` = aynı mp4.
   - Hata olursa bir kez tekrar dene; olmazsa diğerini yine de dene ve raporla. Aynı videoyu iki kez yayınlama.
8. **Kaydı güncelle:** `durum` = `yayinlandi`, `media_id` ekle; commit + push (mesaj `<tarih> <slug> yayinlandi`).
9. **Raporla** (Türkçe, kısa): konu, Reels ve hikaye yayınlandı mı (media id), hata varsa ne.
   Ayrıca takvimde `hazir` durumda kaç gelecek video kaldığını yaz; 1 ya da 0 kaldıysa
   "yeni videoları hazırlamak için sohbet oturumu gerekiyor" diye belirt. Kapak JPEG'ini SendUserFile ile ekle.

## İçerik kuralları (değişmez)

- Fiyat, indirim, kampanya, stok iddiası yazma. Caption'ı değiştirme; takvimdekini aynen kullan.
- Traktör grubu konu dışıdır.
- Rakip marka kötüleme yok; doğrulanmamış teknik iddia yok.

## Yeni video hazırlama (sohbet oturumunda, kullanıcıyla)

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
