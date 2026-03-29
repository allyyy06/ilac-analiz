# 💊 İlaç Analiz Asistanı

Fotoğraf veya kamera ile ilaç kutusunu tara, yapay zeka ile detaylı analiz al.

## Özellikler
- 📷 Kamera veya dosya yükleme ile ilaç kutusu okuma
- 🖼️ Gemini Vision ile akıllı görsel analiz
- 🔡 EasyOCR ile yedek metin okuma (Türkçe + İngilizce)
- 🌐 DuckDuckGo ile gerçek zamanlı web araması
- 🤖 Groq LLaMA ile hızlı ve detaylı analiz
- 📱 Mobil uyumlu Streamlit arayüzü
- 📄 PDF ve metin raporu indirme

## Kurulum

### 1. Bağımlılıkları yükle
```bash
pip install -r requirements.txt
```

### 2. API anahtarlarını ayarla
```bash
copy .env.example .env
```
`.env` dosyasını aç ve API anahtarlarını gir:
```
GROQ_API_KEY=gsk_xxxxx
GEMINI_API_KEY=AIzaSy_xxxxx
```

### 3. Uygulamayı başlat
```bash
streamlit run app.py
```

## API Anahtarları Nereden Alınır?

| Servis | Link | Ücretsiz mi? |
|--------|------|--------------|
| Groq   | https://console.groq.com | ✅ Tamamen ücretsiz |
| Gemini | https://aistudio.google.com | ✅ Ücretsiz (limitli) |

## Proje Yapısı
```
ilac-analiz/
├── app.py                  # Ana Streamlit uygulaması
├── requirements.txt        # Bağımlılıklar
├── .env                    # API anahtarları (paylaşma!)
├── modules/
│   ├── ocr_reader.py       # EasyOCR entegrasyonu
│   ├── gemini_vision.py    # Gemini Vision analizi
│   ├── web_search.py       # DuckDuckGo araması
│   ├── llm_analyzer.py     # Groq LLaMA analizi
│   └── report_generator.py # PDF rapor
├── utils/
│   ├── image_utils.py      # Görsel işleme
│   └── text_utils.py       # Metin temizleme
└── assets/
    ├── style.css           # Özel CSS
    └── fonts/              # PDF için Türkçe fontlar
```

## Streamlit Cloud'a Deploy
1. GitHub'a push et
2. [share.streamlit.io](https://share.streamlit.io) adresine git
3. Repo'yu bağla
4. **Secrets** bölümüne `.env` içeriğini ekle

## ⚠️ Yasal Uyarı
Bu uygulama eğitim amaçlıdır. Tıbbi tavsiye vermez.
İlaç kullanmadan önce mutlaka doktorunuza veya eczacınıza danışınız.
