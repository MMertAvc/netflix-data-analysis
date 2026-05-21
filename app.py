
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

st.title("🎬 Netflix Data Visualization")

# Veri
df = pd.read_csv("netflix_titles.csv")
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['year_added'] = df['date_added'].dt.year

# Yıllara göre içerik
st.subheader("📆 İçerik Sayısı (Yıllara Göre)")
fig1, ax1 = plt.subplots(figsize=(10,4))
sns.countplot(x='year_added', data=df, order=sorted(df['year_added'].dropna().unique()), ax=ax1)
plt.xticks(rotation=45)
st.pyplot(fig1)

# Tür dağılımı
st.subheader("🎞️ İçerik Türleri")
fig2, ax2 = plt.subplots()
sns.countplot(x='type', data=df, ax=ax2)
st.pyplot(fig2)

# En çok içerik sağlayan ülkeler
st.subheader("🌍 En Çok İçerik Sağlayan Ülkeler")
fig3, ax3 = plt.subplots()
df['country'].value_counts().head(10).plot(kind='bar', ax=ax3)
plt.xticks(rotation=45)
st.pyplot(fig3)
