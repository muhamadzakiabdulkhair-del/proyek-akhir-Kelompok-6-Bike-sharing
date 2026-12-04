import json
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Prediksi Bike Sharing",
    page_icon="🚲",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
META_PATH = BASE_DIR / "metadata.json"

@st.cache_data
def muat_metadata():
    with open(META_PATH, encoding="utf-8") as f:
        return json.load(f)

@st.cache_resource
def muat_model(path):
    return joblib.load(path)

meta = muat_metadata()

st.title("🚲 " + meta["judul_aplikasi"])
st.write(
    "Aplikasi estimasi jumlah penyewaan sepeda menggunakan "
    "model Regresi Linear hasil Pertemuan 13."
)
st.caption("Dataset Bike Sharing | Target: cnt")
st.divider()

st.subheader("Pilih Model Prediksi")
pilihan = st.selectbox(
    "Pilih varian model:",
    options=["1", "2"],
    format_func=lambda x: (
        "Varian 1 — Dasar" if x == "1"
        else "Varian 2 — Perlakuan Data"
    )
)

info = meta["varian"][pilihan]
model_path = BASE_DIR / info["file_model"]
model = muat_model(str(model_path))

st.success(f"Model aktif: Varian {pilihan} — {info['nama']}")
st.caption(info["catatan"])

st.subheader("Evaluasi Model pada Data Uji")
c1, c2, c3 = st.columns(3)
c1.metric("MAE", f'{info["mae"]:.2f} penyewaan')
c2.metric("RMSE", f'{info["rmse"]:.2f} penyewaan')
c3.metric("R²", f'{info["r2"]:.4f}')
st.write(f"Jumlah data latih varian ini: **{info['baris_latih']:,} baris**")

st.divider()
st.subheader("Masukkan Kondisi Penyewaan")
st.write(
    "Isi nilai fitur sesuai rentang data latih. "
    "Nilai awal setiap fitur menggunakan median data latih."
)

urutan = meta["kolom_numerik"]
label_kolom = meta["label_kolom"]
rentang = meta["rentang_numerik"]
masukan = {}

with st.form("formulir_prediksi"):
    kolom = st.columns(2)
    for i, nama in enumerate(urutan):
        batas = rentang[nama]
        minimum = float(batas["min"])
        maksimum = float(batas["max"])
        median = float(batas["median"])

        with kolom[i % 2]:
            if batas["bulat"]:
                nilai = st.number_input(
                    label=label_kolom.get(nama, nama),
                    min_value=int(round(minimum)),
                    max_value=int(round(maksimum)),
                    value=int(round(median)),
                    step=1,
                    key=f"input_{nama}",
                )
            else:
                nilai = st.number_input(
                    label=label_kolom.get(nama, nama),
                    min_value=minimum,
                    max_value=maksimum,
                    value=min(max(median, minimum), maksimum),
                    step=0.01,
                    format="%.4f",
                    key=f"input_{nama}",
                )
            masukan[nama] = nilai

    tombol = st.form_submit_button(
        "Prediksi Jumlah Penyewaan",
        use_container_width=True
    )

if tombol:
    data_input = pd.DataFrame([masukan], columns=urutan)
    prediksi = float(model.predict(data_input)[0])

    st.divider()
    st.subheader(f"Hasil Prediksi — Varian {pilihan}")
    st.metric(
        meta["label_target"],
        f"{prediksi:,.2f} {meta['satuan_target']}"
    )

    if prediksi < 0:
        st.warning(
            "Prediksi bernilai negatif. Regresi Linear tidak memiliki "
            "batas bawah prediksi; perlakukan hasil ekstrem ini dengan hati-hati."
        )
    else:
        st.success("Prediksi berhasil dihitung.")

    with st.expander("Lihat data masukan"):
        st.dataframe(data_input, use_container_width=True)

with st.sidebar:
    st.header("Informasi Model")
    st.write("Varian:", pilihan)
    st.write("Nama:", info["nama"])
    st.write("Anggota:", info["anggota"])
    st.write("Target:", meta["target"])
    st.write("Fitur numerik:", meta["kolom_numerik"])
    st.write("Fitur kategorik:", meta["kolom_kategorik"])
    st.write("scikit-learn:", meta["versi_sklearn"])

