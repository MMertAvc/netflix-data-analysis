# Netflix Data Analysis — Exploratory Data Visualization

An exploratory data analysis (EDA) project that analyzes the Netflix titles catalog to uncover trends in content type, genres, release years, ratings, and country of production, with a Streamlit web application for interactive visualizations.

---

## English

### About

This project performs comprehensive exploratory data analysis on the Netflix titles dataset (~8,800 movies and TV shows) to answer questions like: What is the ratio of movies to TV shows? Which countries produce the most content? How has content been added over time? What are the most common genres? Visualizations include bar charts, pie charts, time-series trends, word clouds, and heatmaps. The Streamlit app provides an interactive data exploration dashboard.

### Features

- EDA on Netflix content catalog (~8,800 titles)
- Content breakdown: Movies vs. TV Shows, ratings, durations
- Geographic analysis: top producing countries
- Temporal analysis: content added by year/month
- Genre and director frequency analysis
- Interactive Streamlit dashboard

### Dataset

**Source:** [Kaggle — Netflix Movies and TV Shows](https://www.kaggle.com/datasets/shivamb/netflix-shows)

| File | Size | Status |
|---|---|---|
| `netflix_titles.csv` | 3.24 MB | ✅ Included |

~8,807 Netflix titles with type, title, director, cast, country, date added, release year, rating, duration, and genre.

### Tech Stack

```
Netflix Catalog Data
→ Pandas EDA + Date Parsing + Text Processing
→ Matplotlib / Seaborn / Plotly Visualizations
→ Streamlit Interactive Dashboard
```

**Tech Stack:** Python · pandas · NumPy · matplotlib · seaborn · plotly · Streamlit

### How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Requirements

```
numpy
pandas
matplotlib
seaborn
plotly
streamlit
```

---

## Türkçe

### Hakkında

Bu proje, Netflix başlıklar veri seti (~8.800 film ve TV dizisi) üzerinde kapsamlı keşifsel veri analizi gerçekleştirir. Filmler ile TV dizilerinin oranı nedir? Hangi ülkeler en çok içerik üretir? İçerik zamanla nasıl eklendi? En yaygın türler nelerdir? Görselleştirmeler arasında çubuk grafikler, pasta grafikler, zaman serisi trendleri, kelime bulutları ve ısı haritaları yer alır.

### Özellikler

- Netflix içerik kataloğunda EDA (~8.800 başlık)
- İçerik dağılımı: Filmler vs. TV Dizileri, derecelendirmeler, süreler
- Coğrafi analiz: en fazla içerik üreten ülkeler
- Zamansal analiz: yıl/aya göre eklenen içerik
- Tür ve yönetmen frekans analizi
- Etkileşimli Streamlit gösterge paneli

### Veri Seti

**Kaynak:** [Kaggle — Netflix Filmler ve TV Dizileri](https://www.kaggle.com/datasets/shivamb/netflix-shows)

| Dosya | Boyut | Durum |
|---|---|---|
| `netflix_titles.csv` | 3,24 MB | ✅ Dahil |

Tür, başlık, yönetmen, oyuncular, ülke, eklenme tarihi, yayın yılı, derecelendirme, süre ve tür bilgilerini içeren ~8.807 Netflix başlığı.

### Teknoloji Yığını

```
Netflix Katalog Verisi
→ Pandas EDA + Tarih Ayrıştırma + Metin İşleme
→ Matplotlib / Seaborn / Plotly Görselleştirmeleri
→ Streamlit Etkileşimli Gösterge Paneli
```

**Teknoloji Yığını:** Python · pandas · NumPy · matplotlib · seaborn · plotly · Streamlit

### Nasıl Çalıştırılır

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Gereksinimler

```
numpy
pandas
matplotlib
seaborn
plotly
streamlit
```
