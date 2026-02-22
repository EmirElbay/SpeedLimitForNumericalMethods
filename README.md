# Limit Hız Hesaplama ve Elde Edilen Hız-Zaman Grafiği

Bu proje, bir kütlenin zaman içerisindeki hız değişimini (Hız Sınırı / Terminal Velocity) hesaplar. Limit hıza ulaşır ve **Matplotlib** kütüphanesi ile görselleştirir.

## Kullanılan Teknolojiler
* Python 3
* Matplotlib (Grafik çizimi için)
* Math kütüphanesi (Üssel hesaplamalar için)

## Formül
Hesaplamada kullanılan temel formül:
$$V = \frac{g \cdot m \cdot (1 - e^{-c \cdot t / m})}{c}$$