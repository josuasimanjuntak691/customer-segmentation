import joblib
import numpy as np
import pandas as pd
import streamlit as st


model = joblib.load('model_segmentasi.pkl')

info = {
    'Champions': {
        'ikon': '🏆', 'warna': '#2a9d8f',
        'ciri': 'Baru belanja, sering, dan nilainya besar.',
        'aksi': 'Jaga dengan program loyalitas atau VIP, akses awal produk baru, dan harga khusus grosir.',
    },
    'New / Promising': {
        'ikon': '🌱', 'warna': '#8ab17d',
        'ciri': 'Baru belanja, tapi frekuensi dan nilainya masih kecil.',
        'aksi': 'Dorong pembelian kedua lewat rekomendasi produk dan voucher.',
    },
    'At Risk': {
        'ikon': '⚠️', 'warna': '#e9c46a',
        'ciri': 'Dulu cukup aktif, tapi sudah lama tidak kembali.',
        'aksi': 'Jalankan win-back campaign: email personal dan diskon terbatas waktu.',
    },
    'Lost': {
        'ikon': '💤', 'warna': '#e76f51',
        'ciri': 'Sudah sangat lama tidak belanja dan nilainya kecil.',
        'aksi': 'Cukup kampanye massal berbiaya rendah, misalnya newsletter musiman.',
    },
}

# angka contoh: (recency, frequency, monetary)
contoh = {
    '🏆 Pelanggan setia': (10, 15, 5000.0),
    '🌱 Pelanggan baru': (20, 2, 500.0),
    '⚠️ Mulai menjauh': (200, 4, 1500.0),
    '💤 Lama menghilang': (450, 1, 200.0),
}


def banner():
    st.html("""
    <div style="background: linear-gradient(135deg, #1d3557 0%, #2a6f97 55%, #2a9d8f 100%);
                padding: 32px 36px; border-radius: 18px; color: white;">
        <div style="font-size: 32px; font-weight: 700;">🔮 Cek Segmen Pelanggan</div>
        <div style="font-size: 16px; margin-top: 6px; opacity: 0.95;">
            Isi tiga angka perilaku belanja, lalu lihat segmen dan langkah yang disarankan
        </div>
    </div>
    """)


def isi_contoh(nilai):
    st.session_state['recency'], st.session_state['frequency'], st.session_state['monetary'] = nilai


def run():
    banner()

    st.session_state.setdefault('recency', 30)
    st.session_state.setdefault('frequency', 3)
    st.session_state.setdefault('monetary', 500.0)

    st.write('**Coba cepat dengan contoh:**')
    for kolom, (nama, nilai) in zip(st.columns(4), contoh.items()):
        kolom.button(nama, on_click=isi_contoh, args=(nilai,), width='stretch')

    kolom1, kolom2, kolom3 = st.columns(3)
    recency = kolom1.number_input('📅 Recency (hari)', min_value=1, key='recency',
                                  help='Berapa hari sejak pembelian terakhir')
    frequency = kolom2.number_input('🔁 Frequency (transaksi)', min_value=1, key='frequency',
                                    help='Berapa kali bertransaksi (jumlah invoice)')
    monetary = kolom3.number_input('💷 Monetary (£)', min_value=0.0, step=50.0, key='monetary',
                                   help='Total uang yang dibelanjakan')

    if st.button('Prediksi segmen', type='primary', width='stretch', key='prediksi'):
        data = pd.DataFrame([[recency, frequency, monetary]],
                            columns=['Recency', 'Frequency', 'Monetary'])

        # urutan sama seperti di notebook: log1p -> scaler -> kmeans
        X = model['scaler'].transform(np.log1p(data))
        cluster = int(model['kmeans'].predict(X)[0])
        segmen = model['names'][cluster]
        s = info[segmen]

        st.html(f"""
        <div style="border-left: 8px solid {s['warna']}; background: {s['warna']}26;
                    border-radius: 14px; padding: 22px 26px;">
            <div style="font-size: 13px; opacity: 0.7;">Pelanggan ini termasuk segmen</div>
            <div style="font-size: 32px; font-weight: 700;">{s['ikon']} {segmen}</div>
            <div style="font-size: 15px; margin-top: 4px;">{s['ciri']}</div>
            <div style="font-size: 15px; margin-top: 14px;"><b>Rekomendasi:</b> {s['aksi']}</div>
        </div>
        """)

        # bandingkan dengan pelanggan lain di segmen yang sama
        df = pd.read_csv('customer_segments.csv')
        median = df.loc[df['Segment'] == segmen, ['Recency', 'Frequency', 'Monetary']].median()

        st.write(f'**Dibandingkan nilai tengah (median) segmen {segmen}:**')
        for kolom, nama, nilai, tengah in zip(st.columns(3),
                                              ['Recency (hari)', 'Frequency', 'Monetary (£)'],
                                              [recency, frequency, monetary],
                                              median):
            kolom.metric(nama, f'{nilai:,.0f}', border=True)
            kolom.caption(f'Median segmen: {tengah:,.0f}')


if __name__ == '__main__':
    run()