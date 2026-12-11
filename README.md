# Segmentasi Pelanggan dengan RFM + K-Means

Mengelompokkan 5.839 pelanggan toko online asal Inggris berdasarkan perilaku belanja, supaya strategi marketing bisa tepat sasaran.

**Coba aplikasinya:** [LINK-APLIKASI](https://customer-segmentation-tp6xjw6un3ou3h3wz63rqp.streamlit.app/)

## Latar Belakang
Tidak semua pelanggan sama nilainya. Perusahaan perlu tahu siapa pelanggan terbaiknya, siapa yang mulai menghilang, dan siapa yang baru, agar promo, program loyalitas, dan win-back campaign tidak salah sasaran.

## Dataset
[Online Retail II, UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/502/online+retail+ii)
(Chen, D. (2012), https://doi.org/10.24432/C5CG6D, lisensi CC BY 4.0).
Berisi 1.067.371 baris transaksi dari Desember 2009 sampai Desember 2011.

## Alur Pengerjaan
1. **Pembersihan data:** membuang baris tanpa Customer ID, invoice batal dan penyesuaian, quantity atau harga ≤ 0, kode non-produk, duplikat, serta pembelian asli yang kemudian dibatalkan. Hasilnya 770.593 baris.
2. **Fitur RFM:** Recency (hari sejak belanja terakhir), Frequency (jumlah invoice), Monetary (total belanja).
3. **Preprocessing:** log transform dan StandardScaler karena datanya sangat miring.
4. **Model:** K-Means dengan k = 4 (silhouette 0,365, Davies-Bouldin 0,931). k = 2 memiliki silhouette lebih tinggi (0,44), tetapi terlalu kasar untuk strategi marketing.

## Hasil Segmentasi
| Segmen | Pelanggan | Recency* | Frequency* | Monetary* | Porsi revenue |
|---|---|---|---|---|---|
| Champions | 1.179 (20%) | 17 hari | 13 | £4.877 | **73,5%** |
| New / Promising | 1.251 (21%) | 24 hari | 3 | £715 | 6,3% |
| At Risk | 1.446 (25%) | 184 hari | 4 | £1.445 | 16,5% |
| Lost | 1.963 (34%) | 401 hari | 1 | £269 | 3,7% |

*nilai median

## Rekomendasi
- **Champions:** program loyalitas/VIP, akses awal produk baru, harga khusus grosir.
- **New / Promising:** dorong pembelian kedua lewat rekomendasi produk dan voucher.
- **At Risk:** win-back campaign dengan email personal dan diskon terbatas waktu.
- **Lost:** cukup kampanye massal berbiaya rendah.

## Temuan Menarik
- **Pesanan batal bisa menipu segmentasi.** Pelanggan 16446 awalnya masuk Champions karena pesanan £168 ribu yang dibatalkan di hari yang sama. Belanja aslinya hanya £2,90, sehingga ia seharusnya Lost.
- **Asal negara tidak membedakan segmen.** 91% pelanggan berasal dari United Kingdom, dan porsinya hampir sama di semua segmen (90–93%).

## Keterbatasan
- Pembatalan sebagian (jumlah tidak sama dengan pesanan asli) belum tertangani.
- Pelanggan grosir dan retail masih tercampur.
- Silhouette 0,365 menunjukkan batas antar segmen tidak sepenuhnya tegas.
- Data hanya sampai Desember 2011.

## Struktur Folder
```
├── streamlit_app.py          # file utama aplikasi
├── eda.py                    # halaman EDA
├── prediction.py             # halaman prediksi segmen
├── model_segmentasi.pkl      # scaler + model K-Means
├── customer_segments.csv     # hasil segmentasi per pelanggan
├── requirements.txt
└── notebooks/
    └── clustering_online_retail.ipynb
```

## Menjalankan di Komputer
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Tools
Python, Pandas, Scikit-learn, Matplotlib, Seaborn, Streamlit

## Kontak
[GitHub](https://github.com/josuasimanjuntak691) · [LinkedIn](https://www.linkedin.com/in/josua-simanjuntak1)