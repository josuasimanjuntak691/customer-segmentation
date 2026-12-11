import streamlit as st

import eda
import prediction


st.set_page_config(
    page_title='Segmentasi Pelanggan',
    page_icon='🛍️',
    layout='wide',
    initial_sidebar_state='expanded',
)

st.sidebar.title('🛍️ Menu')
halaman = st.sidebar.radio('Pilih halaman', ('📊 EDA', '🔮 Prediksi'))
st.sidebar.caption('RFM + K-Means • Online Retail II')

if halaman == '📊 EDA':
    eda.run()
else:
    prediction.run()