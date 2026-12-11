import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st


order = ['Champions', 'New / Promising', 'At Risk', 'Lost']
warna = ['#2a9d8f', '#8ab17d', '#e9c46a', '#e76f51']
ikon = ['🏆', '🌱', '⚠️', '💤']
ciri = ['Baru belanja, paling sering, nilainya paling besar',
        'Baru belanja, tapi masih sedikit',
        'Dulu cukup aktif, sekitar 6 bulan tidak kembali',
        'Lebih dari setahun tidak belanja']


def banner():
    st.html("""
    <div style="background: linear-gradient(135deg, #1d3557 0%, #2a6f97 55%, #2a9d8f 100%);
                padding: 40px 36px; border-radius: 18px; color: white;">
        <div style="font-size: 38px; font-weight: 700;">🛍️ Kenali Pelanggan Anda</div>
        <div style="font-size: 18px; margin-top: 8px; opacity: 0.95;">
            Siapa pelanggan terbaik, siapa yang mulai menghilang, dan apa langkah selanjutnya
        </div>
        <div style="font-size: 13px; margin-top: 18px; opacity: 0.8;">
            RFM + K-Means &nbsp;•&nbsp; Online Retail II &nbsp;•&nbsp; Des 2009 – Des 2011
        </div>
    </div>
    """)


def kartu(kolom, i, baris):
    kolom.html(f"""
    <div style="border-top: 6px solid {warna[i]}; background: rgba(128,128,128,0.10);
                border-radius: 12px; padding: 16px; min-height: 265px;">
        <div style="font-size: 28px;">{ikon[i]}</div>
        <div style="font-size: 17px; font-weight: 700;">{order[i]}</div>
        <div style="font-size: 30px; font-weight: 700; color: {warna[i]};">{baris['% Revenue']:.0f}%</div>
        <div style="font-size: 12px; opacity: 0.7;">dari total revenue</div>
        <div style="font-size: 13px; margin-top: 8px;"><b>{baris['Pelanggan']:,.0f}</b> pelanggan</div>
        <div style="font-size: 12px; opacity: 0.8; margin-top: 4px;">{ciri[i]}</div>
    </div>
    """)


def run():
    df = pd.read_csv('customer_segments.csv')

    profil = df.groupby('Segment').agg(
        Pelanggan=('Recency', 'size'),
        Recency=('Recency', 'median'),
        Frequency=('Frequency', 'median'),
        Monetary=('Monetary', 'median'),
        Revenue=('Monetary', 'sum'),
    ).reindex(order)
    profil['% Pelanggan'] = profil['Pelanggan'] / profil['Pelanggan'].sum() * 100
    profil['% Revenue'] = profil['Revenue'] / profil['Revenue'].sum() * 100

    banner()

    # ringkasan
    kolom1, kolom2, kolom3 = st.columns(3)
    kolom1.metric('👥 Jumlah pelanggan', f'{len(df):,}', border=True)
    kolom2.metric('💷 Total belanja', f"£{df['Monetary'].sum() / 1e6:.1f} juta", border=True)
    kolom3.metric('🏆 Porsi revenue Champions', f"{profil.loc['Champions', '% Revenue']:.0f}%", border=True)

    # kartu segmen
    st.subheader('Empat segmen pelanggan')
    for i, kolom in enumerate(st.columns(4)):
        kartu(kolom, i, profil.loc[order[i]])

    st.info('💡 Champions hanya sekitar **20% pelanggan**, tetapi menyumbang sekitar **73% revenue**.')

    # detail
    tab1, tab2, tab3 = st.tabs(['📊 Pelanggan vs Revenue', '🌍 Asal pelanggan', '📋 Tabel profil'])

    with tab1:
        fig, ax = plt.subplots(figsize=(10, 4))
        profil[['% Pelanggan', '% Revenue']].plot(kind='bar', ax=ax, rot=0, color=['#adb5bd', '#2a6f97'])
        for batang in ax.containers:
            ax.bar_label(batang, fmt='%.0f%%')
        ax.set_xlabel('')
        ax.spines[['top', 'right']].set_visible(False)
        st.pyplot(fig)

    with tab2:
        pilihan = st.selectbox('Pilih segmen', ['Semua segmen'] + order)
        data = df if pilihan == 'Semua segmen' else df[df['Segment'] == pilihan]

        # "Unspecified" dan "European Community" bukan nama negara
        negara = data['Country'].value_counts().drop(['Unspecified', 'European Community'], errors='ignore')

        kiri, kanan = st.columns(2)
        kiri.metric('🏠 Dari United Kingdom', f"{negara.get('United Kingdom', 0) / len(data):.0%}", border=True)
        kanan.metric('🌍 Jumlah negara', len(negara), border=True)

        luar = negara.drop('United Kingdom', errors='ignore').head(10)
        fig, ax = plt.subplots(figsize=(10, 4.5))
        sns.barplot(x=luar.values, y=luar.index, color='#2a6f97', ax=ax)
        ax.bar_label(ax.containers[0], padding=3)
        ax.set_title('10 negara terbanyak di luar United Kingdom')
        ax.set_xlabel('Jumlah pelanggan')
        ax.set_ylabel('')
        ax.spines[['top', 'right']].set_visible(False)
        st.pyplot(fig)


    with tab3:
        st.dataframe(profil.drop(columns='Revenue').round(1), width='stretch')
        st.caption('Recency, Frequency, dan Monetary adalah nilai median.')


if __name__ == '__main__':
    run()