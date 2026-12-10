# SPK MAUT Kandang Ayam Petelur

Sistem Pendukung Keputusan (SPK) untuk memilih kondisi lingkungan kandang ayam petelur terbaik menggunakan metode **Multi-Attribute Utility Theory (MAUT)**. Dibangun dengan Python dan Streamlit sebagai tugas akhir mata kuliah Sistem Pendukung Keputusan (Kelompok 6, IF A, Institut Teknologi Dirgantara Adisutjipto).

## Fitur

- Unggah data alternatif (xlsx atau csv)
- Atur sifat (benefit/cost) dan bobot tiap kriteria, dengan validasi jumlah bobot = 1
- Pilih alternatif berdasarkan nomor baris data
- Tampilkan nilai utilitas, utilitas terbobot, nilai akhir (Vi), peringkat, grafik, dan rekomendasi

## Kriteria

| Kode | Kriteria | Sifat | Bobot |
|---|---|---|---|
| C1 | Suhu | Cost | 0,30 |
| C2 | Kelembaban | Benefit | 0,20 |
| C3 | Amonia | Cost | 0,20 |
| C4 | Intensitas cahaya | Benefit | 0,15 |
| C5 | Kebisingan | Cost | 0,15 |

## Rumus

- Benefit: `u = (x - min) / (max - min)`
- Cost: `u = (max - x) / (max - min)`
- Nilai akhir: `Vi = Σ (w × u)`

## Cara Menjalankan

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

Buka `http://localhost:8501`, unggah `Egg_Production_csv.xlsx`, biarkan nomor baris `16,24,46,10,34`, lalu klik **Hitung MAUT**. Hasil yang diharapkan: alternatif **A4** peringkat 1 dengan Vi = 0,6355.

## Struktur Berkas

| Berkas | Fungsi |
|---|---|
| `app.py` | Antarmuka Streamlit (input, pengaturan kriteria, tampilan hasil) |
| `maut.py` | Fungsi `hitung_maut` (utilitas, terbobot, Vi) |
| `requirements.txt` | Daftar pustaka |
| `Egg_Production_csv.xlsx` | Data (hasil perapian dari dataset Kaggle) |

## Dataset

Environmental Effect on Egg Production oleh M. A. H. Faysal, Kaggle (lisensi CC0): https://www.kaggle.com/datasets/faysal1998/environmental-effect-on-egg-production

Catatan: dataset berisi banyak baris duplikat (74 observasi unik dari 481 baris), sehingga alternatif dipilih dari baris yang berbeda.

## Lisensi

MIT. Lihat berkas [LICENSE](LICENSE).
