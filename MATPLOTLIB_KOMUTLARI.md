# MATPLOTLIB KOMUTLARI - TÜRKÇE AÇIKLAMA

## Nedir Matplotlib?
Matplotlib, Python'da grafik çizmek için kullanılan güçlü bir kütüphanedir. 
Çizgili grafikler, barlar, dağılım grafikleri vs. oluşturabilirsiniz.

---

## BAŞLICA KOMUTLAR

### 1. **KÜTÜPHANEYİ İMPORT ETME**
```python
import matplotlib.pyplot as plt
```
- `matplotlib.pyplot` → Grafik çizme kütüphanesini içe aktar
- `as plt` → Kısa isim olarak "plt" kullanmak için

---

### 2. **GRAFİK PENCERESİ OLUŞTURMA**
```python
plt.figure(figsize=(10, 6))
```
- Yeni bir grafik penceresi açar
- `figsize=(10, 6)` → Genişlik: 10 inch, Yükseklik: 6 inch
- Daha büyük numbers = Daha geniş grafik

**Örnek:**
```python
plt.figure(figsize=(12, 8))  # Daha geniş grafik
plt.figure(figsize=(6, 4))   # Daha dar grafik
```

---

### 3. **GRAFİK ÇIZME**
```python
plt.plot(times, speeds, linewidth=2, color='blue')
```

**Açıklama:**
- `times` → X ekseni (yatay) değerleri
- `speeds` → Y ekseni (dikey) değerleri
- `linewidth=2` → Çizgi kalınlığı (1-10 arasında)
  - `linewidth=1` → İnce çizgi
  - `linewidth=3` → Kalın çizgi
- `color='blue'` → Çizgi rengi (tüm renkler: 'red', 'green', 'yellow', 'black', vb.)

**Renkler:**
```python
plt.plot(x, y, color='red')       # Kırmızı
plt.plot(x, y, color='blue')      # Mavi
plt.plot(x, y, color='green')     # Yeşil
plt.plot(x, y, color='black')     # Siyah
plt.plot(x, y, color='purple')    # Mor
plt.plot(x, y, color='orange')    # Turuncu
```

**Çizgi Tipleri:**
```python
plt.plot(x, y, linestyle='-')      # Düz çizgi
plt.plot(x, y, linestyle='--')     # Kesikli çizgi
plt.plot(x, y, linestyle=':')      # Noktalı çizgi
plt.plot(x, y, linestyle='-.')     # Nokta-Çizgi
```

---

### 4. **X EKSENİ ETİKETİ**
```python
plt.xlabel('Zaman (s)', fontsize=12)
```
- X ekseninin (yatay) adını belirler
- `fontsize=12` → Yazı boyutu (10-20 önerilir)
- Daha küçük sayı = Daha küçük yazı
- Daha büyük sayı = Daha büyük yazı

---

### 5. **Y EKSENİ ETİKETİ**
```python
plt.ylabel('Hız (m/s)', fontsize=12)
```
- Y ekseninin (dikey) adını belirler
- Aynı fontsize parametresi

---

### 6. **GRAFİK BAŞLIĞI**
```python
plt.title('Hız Sınırı Grafiği', fontsize=14)
```
- Grafiğin üstüne başlık koyar
- `fontsize=14` → Başlık daha büyük yapılabilir (başlık önemli olduğu için)

---

### 7. **ARKA PLAN IZGARASI**
```python
plt.grid(True, alpha=0.3)
```
- Grafiğe raf ızgarası ekler (daha kolay okuma)
- `True` → Izgarayı aç
- `False` → Izgarayı kapat
- `alpha=0.3` → Saydamlık (0.1 = çok saydam, 0.9 = çok opak)

---

### 8. **BOŞLUKLARI DÜZELT**
```python
plt.tight_layout()
```
- Başlıklar ve eksenler kesişmesin diye
- Hep en sonda kullanılır (çok önemli!)

---

### 9. **GRAFİĞİ DOSYAYA KAYDETME**
```python
plt.savefig('speed_limit_graph.png')
```
- Grafiği PNG dosyası olarak kaydeder
- Dosya aynı klasöre kaydedilir
- Diğer formatlar: `.jpg`, `.pdf`, `.svg`

**Örnekler:**
```python
plt.savefig('grafik.png')        # PNG formatı
plt.savefig('grafik.jpg')        # JPG formatı
plt.savefig('grafik.pdf')        # PDF formatı
plt.savefig('my_graph.png', dpi=300)  # Yüksek kalite
```

---

### 10. **GRAFİĞİ EKRANA GÖSTERME**
```python
plt.show()
```
- Grafiği bir pencerede gösterir (interaktif)
- VS Code'da genelde çalışmaz, bu yüzden savefig kullanırız

---

### 11. **SAÇAK NOKTALAR ÇİZME**
```python
plt.scatter(x, y, color='red', s=50)
```
- Çizgi yerine noktaları gösterir
- `s=50` → Nokta boyutu

---

### 12. **BIR DİZENE BARU OLUŞTURMA**
```python
plt.bar(categories, values, color='green')
```
- Dikdörtgen barlar ile bar grafik çizer
- `categories` → X eksenindeki kategoriler
- `values` → Yükseklik değerleri

---

### 13. **HANGİ YAZTIYI KULLANACAĞINIZı BELİRLEME**
```python
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'DejaVu Sans'
```
- Tüm grafiklerin yazı tipini değiştirir

---

## TAM ÖRNEK KOD

```python
import matplotlib.pyplot as plt

# Veriler
zaman = [0, 1, 2, 3, 4, 5]
sicaklik = [15, 18, 20, 22, 24, 26]

# Grafik oluştur
plt.figure(figsize=(10, 6))
plt.plot(zaman, sicaklik, linewidth=2, color='red')

# Başlık ve etiketler
plt.title('Günlük Sıcaklık Değişimi', fontsize=14)
plt.xlabel('Saat', fontsize=12)
plt.ylabel('Sıcaklık (°C)', fontsize=12)

# İzgara ve kaydetme
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('sicaklik_grafigi.png')

print("Grafik kaydedildi!")
```

---

## HIZLI REFERANS

| Komut | Açıklama |
|-------|----------|
| `plt.figure()` | Grafik penceresi aç |
| `plt.plot()` | Çizgi grafik çiz |
| `plt.scatter()` | Nokta grafiği çiz |
| `plt.bar()` | Bar grafik çiz |
| `plt.title()` | Başlık ekle |
| `plt.xlabel()` | X ekseni adı |
| `plt.ylabel()` | Y ekseni adı |
| `plt.grid()` | Izgara ekle |
| `plt.legend()` | Efsane göster |
| `plt.show()` | Ekranda göster |
| `plt.savefig()` | Dosyaya kaydet |
| `plt.tight_layout()` | Boşlukları düzelt |

---

## RENKLER LİSTESİ

- 'red' - Kırmızı
- 'blue' - Mavi
- 'green' - Yeşil
- 'yellow' - Sarı
- 'orange' - Turuncu
- 'purple' - Mor
- 'pink' - Pembe
- 'brown' - Kahverengi
- 'gray' / 'grey' - Gri
- 'black' - Siyah
- 'white' - Beyaz
- 'cyan' - Açık Mavi
- 'magenta' - Fuşya

---

Sorularınız varsa bana sorun! 🎨📊
