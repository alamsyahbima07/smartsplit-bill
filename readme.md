<<<<<<< HEAD
# SmartSplit Bill

Aplikasi berbasis Streamlit untuk mempermudah pembagian tagihan (split bill) secara otomatis menggunakan bantuan AI. Aplikasi ini memproses foto nota, mengekstrak item secara otomatis, dan memungkinkan pengguna membagi tagihan dengan rekan makan mereka.

## Fitur Utama
- **AI-Powered Receipt Parsing:** Menggunakan model AI (Gemini) untuk membaca foto nota dan mengubahnya menjadi data terstruktur (nama item, jumlah, harga).
- **Flexible Split Logic:** Pengguna dapat menetapkan item kepada peserta yang berbeda.
- **Automated Calculations:** Menghitung total harga, pajak, dan layanan secara otomatis.
- **Reporting:** Menghasilkan ringkasan pembagian tagihan untuk setiap peserta.

## Struktur Proyek
Proyek ini dirancang dengan arsitektur modular untuk memudahkan pengembangan:
- `modules/data/`: Berisi model data (`models.py`) dan utilitas sistem.
- `modules/models/`: Berisi logika AI (`gemini.py`, `loader.py`, `base.py`).
- `modules/views/`: Berisi antarmuka pengguna berbasis Streamlit.
- `modules/controller.py`: Pengatur logika utama aplikasi.

## Persyaratan
- Python 3.10+
- Streamlit
- Pustaka pendukung lainnya (lihat `requirements.txt`)


### Menjalankan dengan Streamlit
gunakan perintah streamlit run app.py


### Perbandingan Untuk Model
Groq dan Gemini
saya memakai 1 foto bill dari menu ayam
untuk perbedaan, tidak ada perbedaan signifikan
hanya di pengunaan code untuk Groq ada beberapa error saja
karena saling tumpuk, dan saya dibantu dengan AI untuk resolve error masalah session_data
yang sifatnya resiprokal terhadap file satu ke yang lain.

overall kedua model cukup baik menangkap dan membaca serta memberikan output

### 

=======
# SmartSplit Bill

Aplikasi berbasis Streamlit untuk mempermudah pembagian tagihan (split bill) secara otomatis menggunakan bantuan AI. Aplikasi ini memproses foto nota, mengekstrak item secara otomatis, dan memungkinkan pengguna membagi tagihan dengan rekan makan mereka.

## Fitur Utama
- **AI-Powered Receipt Parsing:** Menggunakan model AI (Gemini) untuk membaca foto nota dan mengubahnya menjadi data terstruktur (nama item, jumlah, harga).
- **Flexible Split Logic:** Pengguna dapat menetapkan item kepada peserta yang berbeda.
- **Automated Calculations:** Menghitung total harga, pajak, dan layanan secara otomatis.
- **Reporting:** Menghasilkan ringkasan pembagian tagihan untuk setiap peserta.

## Struktur Proyek
Proyek ini dirancang dengan arsitektur modular untuk memudahkan pengembangan:
- `modules/data/`: Berisi model data (`models.py`) dan utilitas sistem.
- `modules/models/`: Berisi logika AI (`gemini.py`, `loader.py`, `base.py`).
- `modules/views/`: Berisi antarmuka pengguna berbasis Streamlit.
- `modules/controller.py`: Pengatur logika utama aplikasi.

## Persyaratan
- Python 3.10+
- Streamlit
- Pustaka pendukung lainnya (lihat `requirements.txt`)

>>>>>>> 61079f4e64c4627650b45d3c292c3555a93759d5
