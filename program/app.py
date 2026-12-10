import pandas as pd
import streamlit as st
from maut import hitung_maut

KRITERIA = ["Suhu", "Kelembaban", "Amonia", "Intensitas_cahaya", "Kebisingan"]
st.set_page_config(page_title="SPK MAUT", layout="wide")
st.title("SPK MAUT: Kondisi Kandang Ayam Petelur")

# 1. Unggah data
file = st.file_uploader("Unggah data (xlsx/csv)", type=["xlsx", "csv"])
if file is None:
    st.info("Unggah file data terlebih dahulu.")
    st.stop()
data = pd.read_csv(file) if file.name.endswith("csv") else pd.read_excel(file)
if not set (KRITERIA) <= set(data.columns):
    st.error(f"Kolom wajib: {KRITERIA}")
    st.stop()

# 2. Atur sifat dan bobot kriteria
st.subheader("Kriteria")
cfg = st.data_editor (
    pd.DataFrame ({
        "Kriteria": KRITERIA,
        "Sifat": ["Cost", "Benefit", "Cost", "Benefit", "Cost"],
        "Bobot": [0.30, 0.20, 0.20, 0.15, 0.15],
    }),
    column_config = {"Sifat": st.column_config.SelectboxColumn(options=["Benefit", "Cost"])},
    hide_index = True,
)
if abs(cfg["Bobot"].sum() - 1) > 1e-9:
    st.error(f"Jumlah bobot harus 1 (sekarang {cfg['Bobot'].sum():.2f})")
    st.stop()

# 3. Pilih alternatif (nomor baris data, tanpa header)
baris = st.text_input("Nomor baris data alternatif", "16,24,46,10,34")
if st.button("Hitung MAUT"):
    idx = [int(x) - 1 for x in baris.split(",")]
    alt = data.loc[idx, KRITERIA].reset_index(drop=True)
    alt.index = [f"A{i + 1}" for i in range(len(alt))]
    sifat = dict(zip(cfg["Kriteria"], cfg["Sifat"]))
    bobot = dict(zip(cfg["Kriteria"], cfg["Bobot"]))
    
# 4. Hitung dan tampilkan hasil
    u, wu, vi = hitung_maut(alt, sifat, bobot)
    st.subheader("Data alternatif"); st.dataframe(alt)
    st.subheader("Nilai utilitas (u)"); st.dataframe(u.round(3))
    st.subheader("Utilitas terbobot (w x u)"); st.dataframe(wu.round(4))
    hasil = pd.DataFrame({"Vi": vi.round(4), "Peringkat": vi.rank(ascending=False).astype(int)})
    st.subheader("Hasil akhir"); st.dataframe(hasil.sort_values("Peringkat"))
    st.bar_chart(vi)
    st.success(f"Rekomendasi: {vi.idxmax()} (Vi = {vi.max():.4f})")