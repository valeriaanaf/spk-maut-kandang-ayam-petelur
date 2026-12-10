# SPK MAUT Kandang Ayam Petelur

Sistem Pendukung Keputusan (SPK) berbasis web untuk memilih kondisi lingkungan kandang ayam petelur terbaik menggunakan metode **Multi-Attribute Utility Theory (MAUT)**. Dibangun dengan Python dan Streamlit sebagai Tugas Akhir mata kuliah Sistem Pendukung Keputusan.

## Identitas Kelompok

- **Kelompok:** 6 (Kelas IF A)
- **Anggota:**
  1. Valerian Ahmad Fauzian (24030013)
  2. Irsan Ali Wardana (24030018)
  3. Septa Pamungkas (24030024)
- **Dosen Pengampu:** Asih Pujiastuti, S.Kom., M.Cs.
- **Institusi:** Program Studi Informatika, Fakultas Teknologi Industri, Institut Teknologi Dirgantara Adisutjipto

## Fitur

- Unggah berkas data alternatif (`.xlsx` atau `.csv`) dengan validasi kolom kriteria
- Pengaturan sifat (`Benefit`/`Cost`) dan bobot tiap kriteria secara interaktif (validasi total bobot = `1`)
- Pemilihan alternatif berdasarkan nomor urut baris data
- Perhitungan otomatis matriks utilitas, utilitas terbobot, nilai akhir ($V_i$), peringkat, grafik batang, dan rekomendasi alternatif terbaik

## Kriteria

| Kode | Kriteria | Nama Kolom Dataset | Sifat | Bobot |
|---|---|---|---|---|
| C1 | Suhu | `Suhu` | Cost | 0,30 |
| C2 | Kelembaban | `Kelembaban` | Benefit | 0,20 |
| C3 | Amonia | `Amonia` | Cost | 0,20 |
| C4 | Intensitas cahaya | `Intensitas_cahaya` | Benefit | 0,15 |
| C5 | Kebisingan | `Kebisingan` | Cost | 0,15 |

## Rumus

- **Benefit:** $u_{ij} = \frac{x_{ij} - \min(x_j)}{\max(x_j) - \min(x_j)}$
- **Cost:** $u_{ij} = \frac{\max(x_j) - x_{ij}}{\max(x_j) - \min(x_j)}$
- **Nilai akhir:** $V_i = \sum_{j=1}^{n} (w_j \times u_{ij})$

*(Catatan: Jika $\max(x_j) = \min(x_j)$ pada suatu kriteria, nilai utilitas ditetapkan `0` untuk mencegah pembagian dengan nol).*

## Cara Menjalankan

1. Pastikan **Python 3.9+** sudah terpasang, lalu instal dependensi:
```bash
   pip install -r requirements.txt
```

2. Jalankan aplikasi Stramlit:
```bash
   python -m streamlit run app.py
```

3. Buka http://localhost:8501, unggah Egg_Production.xlsx, biarkan nomor baris 16, 24, 46, 10, 34 _(nomor urut data setelah baris header, setara baris Excel 17, 25, 47, 11, dan 35)_, lalu **hlik Hitung**.

4. **Hasil yang diharapkan:** Alternatif **A4** menempati **peringkat 1** dengan nilai $V_i = 0,6355$ *(perhitungan manual dengan pembulatan 3 desimal menghasilkan $0,6357$ dengan deviasi $0,0002$)*.

## Struktur Berkas

| Berkas | Fungsi |
|---|---|
| `app.py` | Antarmuka Streamlit (unggah data, pengaturan kriteria, pemilihan alternatif, tampilan hasil & grafik) |
| `maut.py` | Modul inti `hitung_maut` (normalisasi utilitas, utilitas terbobot, dan skor akhir $V_i$) |
| `requirements.txt` | Daftar pustaka Python (`streamlit`, `pandas`, `openpyxl`) |
| `Egg_Production.xlsx` | Dataset bersih siap olah dengan header berbahasa Indonesia |

## Dataset

Bersumber dari *Environmental Effect on Egg Production* oleh M. A. H. Faysal di Kaggle (lisensi CC0): [https://www.kaggle.com/datasets/faysal1998/environmental-effect-on-egg-production](https://www.kaggle.com/datasets/faysal1998/environmental-effect-on-egg-production)

> **Catatan Pra-pemrosesan:** Dataset asli berisi 481 baris dengan banyak duplikasi (hanya 74 observasi unik) serta pemisah desimal titik yang terkonversi menjadi format waktu/tanggal saat dibuka pada pengaturan regional Indonesia. Berkas `Egg_Production.xlsx` pada repositori ini telah dibersihkan, dikonversi kembali ke format numerik desimal yang valid, dan disesuaikan nama kolomnya ke bahasa Indonesia.

## Lisensi

MIT. Lihat berkas [LICENSE](LICENSE).
