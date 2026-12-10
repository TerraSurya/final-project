# Analisis Latensi dan Packet Loss IPv4 vs IPv6

Proyek Analisis Big Data ini membandingkan pengukuran ping ICMP IPv4 dan IPv6 dari probe RIPE Atlas di Indonesia menuju layanan K-root. Analisis menggunakan pasangan probe dan jam yang sama selama 10 November–9 Desember 2026 UTC. Visualisasi waktu menggunakan WIB.

## Cara menjalankan

Jalankan dari folder `final-project` dengan Google Colab CLI resmi. Autentikasi yang diminta CLI dilakukan dengan akun Google yang punya akses runtime. Gunakan runtime CPU. Notebook memeriksa Java 17 atau 21 dan menggunakan PySpark 4.1.3.

1. Jalankan blok Colab CLI di [PLAN.md](PLAN.md#eksekusi-dan-verifikasi-lewat-colab-cli). Mode `smoke` memakai dua pengukuran dari satu probe pada tanggal 9 Desember UTC. Mode `full` mengambil data 30 hari, menjalankan Spark, dan mengunduh arsip.
2. Buka notebook penuh yang menyimpan output sel. Gunakan `full/temuan.md`, `full/ringkasan.csv` dan grafik di arsip untuk memeriksa kesimpulan. Setiap grafik memiliki tabel agregat yang dapat diperiksa ulang.
3. Untuk tes regresi pada mesin yang memiliki Java dan PySpark, jalankan `python -m unittest discover -p test_ripe_atlas.py` dari folder ini.

Data mentah disimpan di runtime dan tidak disertakan ke arsip. Manifest mendokumentasikan status serta jumlah record per batch. Batch yang telah selesai dapat dipakai kembali selama runtime masih tersedia. Jika runtime sudah ditutup, permintaan dijalankan ulang dari API.

## Hasil eksekusi

Uji sampel Colab memproses 698 record. Eksekusi penuh memproses 1.081.686 record dari 360 batch. Setelah pembersihan, 1.079.227 record lolos. Perbandingan packet loss mencakup 54 probe dan 35.786 jam-probe berpasangan.

| Metrik | IPv4 | IPv6 |
| --- | ---: | ---: |
| RTT median | 13,11 ms | 18,55 ms |
| RTT p95 | 92,73 ms | 174,76 ms |
| Packet loss | 0,678% | 11,410% |

[Notebook lengkap dengan output](outputs/analisis_ripe_atlas_full.ipynb) · [Temuan dan batasan](outputs/full/temuan.md) · [Arsip CSV, PNG, dan manifest](outputs/ripe-atlas-outputs.zip)

## Cara membaca perbandingan

- **RTT p50 dan p95** dihitung dari balasan yang memiliki RTT valid. Kedua protokol harus memiliki balasan valid pada probe dan jam yang dibandingkan.
- **Packet loss** dihitung dari total paket yang dikirim dan diterima. Timeout dengan paket terkirim ikut dihitung sebagai loss. Jam ketika tidak tersedia catatan kedua protokol tidak dipakai untuk perbandingan.
- **Anycast dan cakupan.** Layanan yang dituju sama, tetapi instance dan jalur IPv4 dan IPv6 bisa berbeda. Metadata probe menggambarkan snapshot saat pengambilan. Hasil mendeskripsikan probe peserta dan tidak mengukur keseluruhan jaringan Indonesia.

[Sumber RIPE Atlas](https://atlas.ripe.net/docs/getting-started/built-in-measurements.html) · [Skema pengukuran](https://atlas.ripe.net/docs/apis/measurement-result-format/version-5000/) · [Google Colab CLI](https://github.com/googlecolab/google-colab-cli)
