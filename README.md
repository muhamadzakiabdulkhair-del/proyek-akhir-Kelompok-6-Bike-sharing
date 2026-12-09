Prediksi Jumlah Penyewaan Sepeda per Jam dengan Regresi Linear pada Dataset Bike Sharing
Proyek Akhir Pembelajaran Mesin (INF62325) · S1 Informatika, Fakultas Ilmu Tarbiyah dan Keguruan
Universitas Islam Negeri Siber Syekh Nurjati Cirebon · Kelas 5B · Kelompok 6 · Semester V 2026/2027
Streamlit App
🔗 Aplikasi web (demo langsung): https://proyek-akhir-kelompok-6-bike-sharing-exno6jzhmdytcrcjd7x5dk.streamlit.app/

Repository ini membangun model regresi linear untuk memprediksi jumlah penyewaan sepeda per jam berdasarkan informasi waktu, kalender, dan kondisi cuaca. Dua varian model dibandingkan, kemudian model dengan hasil evaluasi lebih baik dikemas ke dalam aplikasi web Streamlit.

Ringkasan hasil: Varian 1 memperoleh hasil sedikit lebih baik daripada Varian 2, dengan MAE 105,82, RMSE 141,02, dan R² 0,3831 pada data uji. Selisih antarkedua varian sangat kecil. Nilai R² menunjukkan bahwa model hanya menjelaskan sebagian variasi jumlah penyewaan; hasil prediksi belum dapat dianggap sangat akurat.
Daftar Isi
- Tim
- Pertanyaan Analitik
- Dataset
- Temuan Eksplorasi Data
- Struktur Repository
- Alur Kerja dan Metodologi
- Hasil
- Kesimpulan
- Aplikasi Web
- Keterbatasan
- Cara Menjalankan
- Status Pengerjaan
- Sumber Data
Tim
Anggota	NIM	Peran
Muhammad Zaki Abdul Khair	2488010053	Varian 1: Regresi Linear dasar
Fadheel Abdillah Husen	2488010013	Varian 2: Regresi Linear dengan standardisasi
Anggota ketiga	—	Varian 3: belum ada identitas dan artefak hasil yang tersedia pada berkas proyek yang diperiksa


Praproses bersama, eksperimen varian, perbandingan hasil, dan pengemasan model mengikuti artefak yang tersedia di repository. Informasi anggota ketiga dan hasil Varian 3 perlu dilengkapi oleh kelompok apabila memang ada.
Pertanyaan Analitik
Apakah model Linear Regression dapat memperkirakan jumlah penyewaan sepeda per jam berdasarkan fitur waktu, kalender, dan cuaca? Di antara dua varian yang diuji, varian mana yang menghasilkan MAE dan RMSE lebih rendah serta R² lebih tinggi pada data uji yang sama?
Dataset
Bike Sharing Dataset dari UCI Machine Learning Repository. Dataset berisi catatan penyewaan sepeda Capital Bikeshare di Washington, D.C. selama tahun 2011–2012.
- Berkas yang digunakan: hour.csv.
- Data mentah: 17.379 baris × 17 kolom.
- Satu baris merepresentasikan satu jam operasional.
- Target: cnt, yaitu total jumlah sepeda yang disewa pada jam tersebut.
- Dataset asli: UCI Bike Sharing Dataset.
Kolom	Arti	Peran
season	Musim (1–4)	Fitur
yr	Tahun (0 = 2011, 1 = 2012)	Fitur
mnth	Bulan (1–12)	Fitur
hr	Jam (0–23)	Fitur
holiday	Indikator hari libur	Fitur
weekday	Hari dalam minggu	Fitur
workingday	Indikator hari kerja	Fitur
weathersit	Kategori kondisi cuaca	Fitur
temp	Suhu ternormalisasi	Fitur
atemp	Suhu terasa ternormalisasi	Fitur
hum	Kelembapan ternormalisasi	Fitur
windspeed	Kecepatan angin ternormalisasi	Fitur
cnt	Total penyewaan sepeda per jam	Target
casual	Penyewaan pengguna kasual	Dikeluarkan dari fitur karena kebocoran target
registered	Penyewaan pengguna terdaftar	Dikeluarkan dari fitur karena kebocoran target
instant	Nomor indeks catatan	Identifier, bukan fitur prediksi
dteday	Tanggal pencatatan	Tidak digunakan sebagai prediktor pada model


Temuan Eksplorasi Data
Eksplorasi lengkap beserta grafik tersedia pada notebook EDA_Tahap1_KELOMPOK_6_BikeSharing.ipynb. Temuan utama yang memengaruhi praproses dan pemodelan:
1. Tidak ditemukan missing value NaN, duplikasi, atau kolom konstan.
2. Anomali kelembapan: terdapat 22 baris dengan hum = 0 pada 10 Maret 2011. Baris-baris tersebut dihapus karena diduga merupakan kegagalan pencatatan sensor.
3. Kategori cuaca: terdapat 3 baris dengan weathersit = 4. Kategori tersebut digabungkan ke kategori 3.
4. Nilai kecepatan angin nol: terdapat 2.180 baris windspeed = 0. Nilai ini dipertahankan karena dapat merepresentasikan kondisi angin sangat rendah atau pencatatan nol.
5. Kebocoran target: cnt sama persis dengan casual + registered pada seluruh 17.379 baris. Karena itu, casual dan registered tidak boleh digunakan sebagai fitur prediksi.
6. Identifier: instant hanya merupakan nomor urut data sehingga dikeluarkan dari fitur.
Setelah pembersihan, data berisi 17.357 baris dan 14 kolom. Target cnt memiliki skewness sekitar 1,277, median 142, dan rata-rata 189,5. Korelasi fitur numerik dengan target antara lain temp 0,405, atemp 0,401, hr 0,394, hum −0,323, dan windspeed 0,093. Korelasi temp dan atemp sangat tinggi, sekitar 0,988.
Struktur Repository
Struktur utama repository berdasarkan berkas proyek yang tersedia:
proyek-akhir-Kelompok-6-Bike-sharing/
├── README.md
├── EDA_Tahap1_KELOMPOK_6_BikeSharing.ipynb
├── [berkas proposal kelompok]
├── Pertemuan_12_penyiapan dan dasar/
│   ├── data_mentah.csv
│   ├── P12_Data_Bersama.ipynb
│   └── p12_data.joblib
├── Pertemuan_13_varian dan pemilihan/
│   ├── README.md
│   ├── model_terpilih.joblib
│   ├── p13_metrik.json
│   ├── varian1_hasil.json
│   ├── varian1.joblib
│   ├── varian2_hasil.json
│   └── varian2.joblib
├── bike-sharing/
│   ├── app.py
│   ├── metadata.json
│   ├── requirements.txt
│   ├── varian1.joblib
│   └── varian2.joblib
└── website/
    └── [salinan/artefak pendukung aplikasi]
Nama atau isi berkas dapat berbeda jika repository diperbarui. Periksa isi folder pada branch yang digunakan sebelum menjalankan notebook atau aplikasi.
Alur Kerja dan Metodologi
Alur proyek:
Dataset UCI (hour.csv)
        │
        ▼
Eksplorasi dan pembersihan data (EDA)
        │
        ▼
Penyiapan data bersama (Pertemuan 12)
        │
        ├── Varian 1: Linear Regression dasar
        │
        └── Varian 2: StandardScaler + Linear Regression
                    │
                    ▼
          Perbandingan dan pemilihan model
                    │
                    ▼
          Ekspor pipeline dan metadata
                    │
                    ▼
             Aplikasi web Streamlit
Prinsip yang dijaga dalam eksperimen:
- Target dan fitur ditetapkan secara eksplisit. Target adalah cnt; casual, registered, dan instant tidak digunakan sebagai fitur.
- Satu pembagian data untuk perbandingan. Data dibagi menggunakan train_test_split(test_size=0.2, random_state=42). Sidik pembagian data uji yang tercatat adalah 107dcfbcc361cc41.
- Imputasi berada di dalam pipeline. Kedua varian menggunakan SimpleImputer(strategy="median").
- Evaluasi dilakukan pada data uji yang sama. Perbandingan metrik dilakukan agar hasil kedua varian dapat dibandingkan secara adil.
- Tidak ada fitur kategorikal yang di-one-hot-encode pada dua pipeline hasil yang tersedia. Fitur yang digunakan diperlakukan sebagai masukan numerik.
Dua varian yang diuji
Varian	Pengerja	Konfigurasi
1	Muhammad Zaki Abdul Khair	SimpleImputer median + LinearRegression, tanpa standardisasi
2	Fadheel Abdillah Husen	Filter pencilan IQR pada data latih, SimpleImputer median + StandardScaler + LinearRegression


Kedua varian menggunakan 12 fitur: season, yr, mnth, hr, holiday, weekday, workingday, weathersit, temp, atemp, hum, dan windspeed.
Hasil
Tolok ukur dan hasil data uji
Model	MAE	RMSE	R²
Baseline (prediksi rata-rata)	141,576	179,589	−0,0004
Varian 1: Linear Regression dasar	105,818	141,021	0,3831
Varian 2: StandardScaler + Linear Regression	106,069	141,136	0,3821


Pemeriksaan pada data latih dan validasi silang
Metrik	Varian 1	Varian 2
R² data latih	0,3913	0,3876
Rata-rata R² validasi silang	0,3895	0,3857
Simpangan baku R² validasi silang	0,0165	0,0171


Varian 1 sedikit unggul pada ketiga metrik data uji. Namun, selisihnya sangat kecil: MAE berbeda sekitar 0,25 sepeda, RMSE sekitar 0,11, dan R² sekitar 0,001. Karena itu, hasil ini lebih tepat dibaca sebagai keunggulan tipis pada eksperimen ini, bukan bukti bahwa standardisasi selalu memperburuk regresi linear.
Kesimpulan
- Varian 1 dipilih sebagai model dengan hasil data uji sedikit lebih baik: MAE 105,82, RMSE 141,02, dan R² 0,3831.
- Kedua varian mengungguli baseline prediksi rata-rata.
- Nilai R² sekitar 0,38 menunjukkan kemampuan penjelasan model masih terbatas. Masih ada variasi jumlah penyewaan yang tidak dijelaskan oleh 12 fitur.
- Standardisasi pada Varian 2 tidak memberikan peningkatan metrik pada eksperimen ini.
- Hasil tidak boleh ditafsirkan sebagai prediksi yang selalu tepat untuk setiap jam atau sebagai hubungan sebab-akibat.
Aplikasi Web
🔗 Demo langsung: https://proyek-akhir-kelompok-6-bike-sharing-exno6jzhmdytcrcjd7x5dk.streamlit.app/

Aplikasi dibangun menggunakan Streamlit dan menyediakan pilihan model Varian 1 atau Varian 2, menampilkan metrik evaluasi, menerima nilai fitur, dan menghasilkan estimasi jumlah penyewaan sepeda per jam.

Masukan model terdiri dari 12 fitur numerik:
Masukan	Rentang pada metadata
season	1–4
yr	0–1
mnth	1–12
hr	0–23
holiday	0–1
weekday	0–6
workingday	0–1
weathersit	1–3
temp	0,02–0,98
atemp	0–1
hum	0,08–1
windspeed	0–0,8507


Nilai temp, atemp, hum, dan windspeed mengikuti skala ternormalisasi pada dataset, bukan satuan suhu, kelembapan, atau kecepatan angin sehari-hari. Keluaran aplikasi adalah prediksi jumlah sepeda yang disewa (cnt) dalam satu jam.

Berkas aplikasi yang tersedia di folder bike-sharing/:
- app.py — kode aplikasi Streamlit.
- metadata.json — informasi fitur, rentang masukan, dan metrik.
- requirements.txt — dependensi aplikasi.
- varian1.joblib dan varian2.joblib — artefak pipeline model.
Keterbatasan
- Nilai R² sekitar 0,38 menunjukkan kemampuan prediksi model masih terbatas.
- Hubungan suhu dan suhu terasa sangat kuat (korelasi sekitar 0,988), sehingga keduanya membawa informasi yang saling tumpang tindih.
- Terdapat 165 jam yang tidak tercatat dalam dataset; hal ini menjadi keterbatasan data.
- windspeed = 0 dipertahankan karena maknanya tidak dapat dipastikan hanya dari nilai tersebut.
- Regresi linear tidak membatasi hasil prediksi agar selalu non-negatif. Aplikasi perlu memperingatkan pengguna apabila hasil prediksi berada di bawah nol.
- Hasil model bergantung pada distribusi data Washington, D.C. tahun 2011–2012 dan belum tentu berlaku pada kota, periode, atau sistem penyewaan sepeda lain.
- Identitas anggota ketiga dan artefak Varian 3 belum tersedia pada sumber proyek yang diperiksa.
Cara Menjalankan
Opsi 1: buka aplikasi yang sudah di-deploy
Buka tautan berikut:

https://proyek-akhir-kelompok-6-bike-sharing-exno6jzhmdytcrcjd7x5dk.streamlit.app/
Opsi 2: jalankan aplikasi di komputer sendiri
git clone https://github.com/muhamadzakiabdulkhair-del/proyek-akhir-Kelompok-6-Bike-sharing.git
cd proyek-akhir-Kelompok-6-Bike-sharing

python -m venv .venv
Aktifkan lingkungan virtual:
# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
Pasang dependensi dan jalankan aplikasi:
pip install -r bike-sharing/requirements.txt
streamlit run bike-sharing/app.py
Aplikasi biasanya dapat dibuka melalui http://localhost:8501.
Opsi 3: jalankan notebook
Buka notebook EDA dan notebook pada folder Pertemuan 12 serta Pertemuan 13 menggunakan Jupyter Notebook atau Google Colab. Pastikan dataset dan artefak .joblib berada pada lokasi yang sesuai dengan path yang digunakan di notebook.
Status Pengerjaan
- [x] Eksplorasi dan pembersihan dataset.
- [x] Penyiapan data bersama dan pembagian data.
- [x] Eksperimen Varian 1.
- [x] Eksperimen Varian 2.
- [x] Perbandingan metrik dan pemilihan model dari varian yang tersedia.
- [x] Ekspor artefak model dan metadata aplikasi.
- [x] Aplikasi Streamlit tersedia melalui tautan publik.
- [ ] Melengkapi identitas anggota ketiga dan hasil Varian 3 jika memang menjadi bagian pembagian tugas kelompok.
- [ ] Melakukan pemeriksaan ulang konsistensi prediksi antara pipeline tersimpan dan aplikasi pada deployment publik.
Sumber Data
Fanaee-T, H. dan Gama, J. Bike Sharing Dataset. UCI Machine Learning Repository.

https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset

Repository proyek: https://github.com/muhamadzakiabdulkhair-del/proyek-akhir-Kelompok-6-Bike-sharing
