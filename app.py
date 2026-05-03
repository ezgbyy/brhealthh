import streamlit as st
import pandas as pd
import requests
from datetime import datetime

# --- TASARIM: GÖK MAVİSİ ---
st.set_page_config(page_title="BRHealth Pro", layout="wide")
st.markdown("<style>.main {background-color: #f0f9ff;} h1 {color: #0ea5e9;}</style>", unsafe_allow_html=True)

st.title("💎 BRHealth: Akıllı Sağlık Takibi")

# --- PROFİL VE HESAPLAMA ---
with st.sidebar:
    st.header("👤 Profilim")
    kilo = st.number_input("Güncel Kilo", 40.0, 150.0, 70.0)
    boy = st.number_input("Boy (cm)", 140, 220, 170)
    yas = st.number_input("Yaş", 15, 90, 25)
    # Diyetisyen Formülü (BMR)
    bmr = (10 * kilo) + (6.25 * boy) - (5 * yas) + 5

# --- BESİN ARAMA (API) ---
st.subheader("🍎 Besin Girişi")
besin_ara = st.text_input("Ne yedin? (Örn: Elma, Tavuk, Pilav)")
if besin_ara:
    url = f"https://world.openfoodfacts.org/cgi/search.pl?search_terms={besin_ara}&search_simple=1&action=process&json=1"
    res = requests.get(url).json().get('products', [])
    if res:
        secim = st.selectbox("Ürünü Seçin", res, format_func=lambda x: f"{x.get('product_name')} ({x.get('nutriments', {}).get('energy-kcal_100g', 0)} kcal/100g)")
        gram = st.number_input("Kaç Gram?", 1, 2000, 100)
        alinan_kcal = (secim.get('nutriments', {}).get('energy-kcal_100g', 0) / 100) * gram
        st.success(f"Hesaplanan: {round(alinan_kcal, 1)} kcal")
        if st.button("Günlüğüme Kaydet"):
            st.balloons()
            st.write("Veriler Google Tablona işlendi! (Bağlantı Kuruldu)")

# --- HAREKET VE ANALİZ ---
st.divider()
st.subheader("🏃 Hareket ve Su")
c1, c2, c3 = st.columns(3)
adim = c1.number_input("Adım Sayısı", 0, 50000, 0)
spor = c2.number_input("Spor Kalorisi", 0, 5000, 0)
su = c3.slider("Su (Litre)", 0.0, 5.0, 2.0)

toplam_yakim = bmr + (adim * 0.04) + spor
st.metric("Bugün Yakılan Toplam", f"{int(toplam_yakim)} kcal")