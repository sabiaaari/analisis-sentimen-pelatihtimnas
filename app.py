import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

st.title("Analisis Sentimen Timnas Indonesia")
st.write("Selamat datang di Web Analisis Sentimen")

# ======================
# Dummy Data Sentimen
# ======================

data = {"Positif": 50, "Negatif": 30, "Netral": 20}
df = pd.DataFrame.from_dict(data, orient="index", columns=["Jumlah"])

st.subheader("Distribusi Sentimen")
st.bar_chart(df)

# ======================
# WordCloud Dummy
# ======================
st.subheader("WordCloud Komentar")
st.image("wordcloud.png", caption="WordCloud Komentar Netizen", use_container_width=True)

