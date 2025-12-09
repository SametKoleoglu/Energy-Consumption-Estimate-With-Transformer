# Trafo Tabanlı Enerji Tüketimi Tahmini

Bu proje, zaman serisi verilerini kullanarak evsel enerji tüketimini tahmin etmek için bir Transformer modelinin nasıl kullanılacağını gösteren bir derin öğrenme uygulamasıdır. Proje, UCI Machine Learning Repository'den alınan "Individual household electric power consumption" veri setini kullanmaktadır.

Model, geçmiş tüketim verilerine dayanarak gelecekteki enerji tüketimini (`Global_active_power`) tahmin etmek üzere eğitilmiştir.

---

## 📂 Proje Yapısı

Proje, modüler ve anlaşılır bir kod tabanı sağlamak amacıyla aşağıdaki gibi yapılandırılmıştır:

```
EnergyConsumptionEstimateWithTransformer/
├── data/
│   └── household_power_consumption.txt  # Ham veri seti
├── src/
│   ├── __init__.py
│   ├── data_preprocessing.py            # Veri yükleme, temizleme ve ön işleme adımları
│   ├── model.py                         # PyTorch ile Transformer modelinin tanımı
│   ├── train.py                         # Model eğitim ve doğrulama döngüleri
│   └── main.py                          # Ana yürütme betiği, tüm süreci yönetir
├── .gitignore
├── requirements.txt                     # Gerekli Python kütüphaneleri
└── README.md                            # Bu dosya
```

---

## 🛠️ Kullanılan Teknolojiler ve Kütüphaneler

*   **Python 3.x**
*   **PyTorch**: Derin öğrenme modelini oluşturmak ve eğitmek için.
*   **Pandas**: Veri setini yüklemek, işlemek ve manipüle etmek için.
*   **NumPy**: Sayısal hesaplamalar ve veri dönüşümleri için.
*   **Scikit-learn**: Veri normalizasyonu (MinMaxScaler) ve metrik hesaplamaları için.
*   **Matplotlib**: Sonuçları ve eğitim sürecini görselleştirmek için.

---

## 🚀 Kurulum ve Çalıştırma

Projeyi yerel makinenizde çalıştırmak için aşağıdaki adımları izleyin.

### 1. Veri Setini İndirin

Bu proje, "Individual household electric power consumption" veri setini kullanır. Veri setini aşağıdaki linkten indirip `data/` klasörünün içine `household_power_consumption.txt` adıyla kaydedin:

*   UCI Machine Learning Repository: Veri Seti Linki

### 2. Projeyi Klonlayın

```bash
git clone <proje-repository-url>
cd EnergyConsumptionEstimateWithTransformer
```

### 3. Sanal Ortam Oluşturun ve Aktif Edin (Önerilir)

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Gerekli Kütüphaneleri Yükleyin

Proje bağımlılıklarını `requirements.txt` dosyasını kullanarak yükleyin.

```bash
pip install -r requirements.txt
```

### 5. Projeyi Çalıştırın

Tüm kurulum adımları tamamlandıktan sonra, ana betiği çalıştırarak veri ön işleme, model eğitimi ve değerlendirme sürecini başlatabilirsiniz.

```bash
python src/main.py
```

`main.py` betiği çalıştırıldığında aşağıdaki adımları sırasıyla gerçekleştirir:
1.  `data/household_power_consumption.txt` dosyasını yükler.
2.  Veriyi temizler, eksik değerleri doldurur ve saatlik olarak yeniden örnekler.
3.  Veriyi normalize eder ve eğitim, doğrulama, test setlerine ayırır.
4.  Transformer modelini başlatır.
5.  Modeli belirtilen epoch sayısı kadar eğitir.
6.  Eğitim sonunda test seti üzerinde modelin performansını değerlendirir ve sonuçları konsola yazdırır.
7.  (İsteğe bağlı) Eğitim kayıplarını ve tahmin sonuçlarını gösteren grafikleri oluşturur.

---

## ⚙️ Model ve Parametreler

*   **Model Mimarisi**: Proje, PyTorch'un `nn.TransformerEncoder` katmanını temel alan bir Transformer mimarisi kullanır. Model, girdi dizisini işlemek için bir girdi katmanı (embedding), konumsal kodlama (positional encoding), birden çok Transformer bloğu ve sonucu üretmek için bir çıktı katmanından (linear layer) oluşur.
*   **Hiperparametreler**: Modelin boyutu, katman sayısı, öğrenme oranı, batch boyutu gibi tüm önemli hiperparametreler `src/main.py` dosyasının başlangıcında tanımlanmıştır ve buradan kolayca değiştirilebilir.

---

## 🤝 Katkıda Bulunma

Katkılarınız projeyi daha da ileriye taşıyacaktır. Lütfen bir "pull request" açmaktan veya "issue" bildirmekten çekinmeyin.

1.  Projeyi Fork'layın.
2.  Yeni bir özellik dalı oluşturun (`git checkout -b feature/yeni-ozellik`).
3.  Değişikliklerinizi commit'leyin (`git commit -m 'Yeni bir özellik eklendi'`).
4.  Dalınızı push'layın (`git push origin feature/yeni-ozellik`).
5.  Bir Pull Request açın.