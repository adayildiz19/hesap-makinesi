# Hesap Makinesi

Tkinter ile geliştirilmiş modern ve kullanıcı dostu bir masaüstü hesap makinesi uygulaması.

---

## Özellikler

- Temel aritmetik işlemler: **Toplama (+), Çıkarma (-), Çarpma (×), Bölme (÷)**
- Ondalıklı sayı desteği
- İşaret değiştirme (±)
- Yüzde hesaplama (%)
- Temizle (C) butonu
- Sıfıra bölme hatası kontrolü
- Modern ve renkli arayüz
- Hover efektleri
- Sabit pencere boyutu (400x600)

---

## Gereksinimler

- Python 3.7 veya üzeri
- Tkinter (Python ile birlikte gelir, ekstra kurulum gerekmez)

> **Not:** Windows, macOS ve Linux'ta Tkinter genellikle Python kurulumuyla birlikte gelir.  
> Linux'ta bazen ayrıca yüklemek gerekebilir:
> ```bash
> sudo apt install python3-tk
> ```

---

## Kurulum ve Çalıştırma

1. Dosyayı bilgisayarınıza indirin.
2. Terminalde şu komutu çalıştırın:

```bash
python HesapMakinesi.py
```

veya

```bash
python3 HesapMakinesi.py
```

Uygulama açıldığında hemen kullanmaya başlayabilirsiniz.

---

## Dosya Yapısı

```
hesap-makinesi/
├── HesapMakinesi.py    # Ana uygulama
└── README.md           # Bu dosya
```

---

## Kullanım

| Buton | İşlev                          |
|-------|--------------------------------|
| `0-9` | Sayı girişi                    |
| `.`   | Ondalık nokta                  |
| `+`   | Toplama                        |
| `-`   | Çıkarma                        |
| `×`   | Çarpma                         |
| `÷`   | Bölme                          |
| `=`   | Sonucu hesapla                 |
| `C`   | Ekranı ve işlemleri temizle    |
| `±`   | İşareti değiştir (+/-)         |
| `%`   | Yüzde hesapla                  |

### Örnek Kullanım

1. `12` yazın
2. `+` butonuna tıklayın
3. `8` yazın
4. `=` butonuna tıklayın → Sonuç: **20**

---

## Kod Yapısı

Uygulama `Calculator` sınıfı üzerine kuruludur:

| Metod              | Açıklama                              |
|--------------------|---------------------------------------|
| `__init__()`       | Pencere ve değişkenleri başlatır      |
| `create_widgets()` | Arayüz elemanlarını oluşturur         |
| `button_click()`   | Buton tıklamalarını yönetir           |
| `handle_number()`  | Sayı girişini işler                   |
| `handle_operator()`| Operatör seçimini yönetir             |
| `calculate()`      | Hesaplama işlemini yapar              |
| `clear()`          | Ekranı ve değişkenleri sıfırlar       |
| `toggle_sign()`    | Sayının işaretini değiştirir          |
| `percentage()`     | Yüzde hesaplar                        |

---

## Geliştirme Fikirleri (Roadmap)

- [ ] Klavye desteği (sayı ve operatör tuşları)
- [ ] Geçmiş işlemler listesi
- [ ] Bilimsel hesap makinesi modu (sin, cos, tan, √, x² vb.)
- [ ] Karanlık / Aydınlık tema seçeneği
- [ ] Hafıza butonları (M+, M-, MR, MC)
- [ ] Kopyala / Yapıştır desteği
- [ ] Daha gelişmiş hata yönetimi

---

## Bilinen Durumlar

- Sıfıra bölme işleminde hata mesajı gösterilir ve ekran temizlenir.
- Çok uzun sonuçlarda ekran taşması olabilir (geliştirilebilir).
- Şu an sadece temel işlemler desteklenmektedir.

---

## Katkıda Bulunma

1. Projeyi **fork** edin
2. Yeni bir branch oluşturun (`git checkout -b ozellik/yeni-ozellik`)
3. Değişikliklerinizi yapın
4. Commit atın
5. Pull Request gönderin

Katkılarınız memnuniyetle karşılanır!

---

## Lisans

Bu proje eğitim ve kişisel kullanım amaçlıdır.  
İstediğiniz gibi kullanabilir, değiştirebilir ve dağıtabilirsiniz.
```
