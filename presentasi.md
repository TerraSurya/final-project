# Big Data Analytics: Analisis Latensi dan Packet Loss IPv4 vs IPv6 dari Probe RIPE Atlas di Indonesia

## Naskah kelompok · sekitar 12 menit

### 00.00–02.00 · Latar belakang dan pertanyaan

Sebuah jaringan dapat menyediakan IPv4 dan IPv6 secara bersamaan. Bagi operator, mengetahui perbedaan latensi dan packet loss membantu menentukan probe dan waktu yang perlu diperiksa lebih lanjut. Kami membandingkan kedua protokol dari probe RIPE Atlas di Indonesia menuju layanan K-root. Kami bertanya bagaimana perbedaan latensi median dan p95, kapan selisih packet loss terbesar, dan apakah polanya serupa antarprobe.

### 02.00–05.00 · Dataset dan pemrosesan

Tampilkan sumber data beserta periode 10 November–9 Desember 2026 UTC. Measurement 1001 memuat ping IPv4 dan 2001 memuat ping IPv6. Satu record pengukuran mencatat waktu, ID probe, jumlah paket dikirim dan diterima, serta RTT balasan yang tersedia. Tunjukkan bahwa kami memperoleh **1.081.686 record dari 360 batch** dan mempertahankan **1.079.227 record** setelah membersihkan 2.459 record yang tidak memenuhi aturan validasi.

Tampilkan notebook yang dijalankan melalui Colab CLI. Jelaskan cara Spark menyaring waktu, menghapus duplikasi, menggabungkan metadata berdasarkan ID probe, dan memasangkan jam pengukuran. Timeout dengan paket terkirim masuk ke perhitungan loss. RTT memerlukan balasan yang berhasil dan valid.

### 05.00–10.00 · Grafik dan temuan

- **Distribusi RTT, sekitar 2 menit.** Median IPv4 adalah **13,11 ms** dan median IPv6 **18,55 ms**. Pada p95, nilainya **92,73 ms** dan **174,76 ms**. Jelaskan bahwa p95 adalah ambang yang mencakup kira-kira 95% balasan. Jumlah balasan yang digunakan untuk RTT adalah 1.430.757 untuk IPv4 dan 1.419.393 untuk IPv6. [Grafik RTT](outputs/full/rtt_distribution.png)
- **Selisih p95 antarprobe, sekitar 1,5 menit.** Nilai positif berarti p95 IPv6 lebih tinggi. Dari 50 probe yang bisa dibandingkan untuk RTT, 33 memiliki p95 lebih tinggi pada IPv6 dan 17 lebih rendah. Tiga probe memiliki ASN IPv4 dan IPv6 yang berbeda pada snapshot metadata. [Grafik selisih p95](outputs/full/p95_delta_by_probe.png)
- **Heatmap packet loss, sekitar 1,5 menit.** Secara agregat, loss IPv4 **0,678%** dan IPv6 **11,410%**. Selisih per jam terbesar terlihat pada **3 Desember pukul 04.00 WIB**, dengan loss 0,22% dari 2.295 paket IPv4 dan 16,61% dari 2.288 paket IPv6 pada 51 probe. Sel abu-abu berarti data untuk sel itu tidak tersedia. [Heatmap packet loss](outputs/full/loss_heatmap.png)

### 10.00–12.00 · Kesimpulan dan batasan

Tekankan bahwa analisis packet loss mencakup **54 probe dan 35.786 jam-probe berpasangan**. Di sampel ini, packet loss dan p95 RTT agregat lebih tinggi pada IPv6, tetapi p95 IPv6 lebih rendah pada 17 probe. Karena pengukuran ini menuju K-root, titik layanan anycast dan jalur jaringan bisa berbeda. Jadikan temuan sebagai dasar memilih probe dan waktu untuk investigasi performa lanjutan.

## Deskripsi YouTube

> Proyek kelompok ini menganalisis latensi dan packet loss IPv4 dan IPv6 dari probe RIPE Atlas di Indonesia menuju layanan K-root. Kami mengolah data ping dengan PySpark di Google Colab dan membandingkan kedua protokol pada probe serta jam yang sama.
>
> Kelompok — [nama kelompok]
>
> Kelas — [kelas]
>
> Anggota — [nama lengkap anggota sesuai daftar resmi]
>
> #datalearns247 #belajarbigdata #ngulikbigdata

## Pengumpulan

Setiap anggota mengunggah video berdurasi 10–15 menit ke kanal YouTube masing-masing paling lambat **Minggu, 27 Desember 2026**. Berlangganan kanal dataLearns247, simpan tangkapan layar sebagai bukti di Google Drive, dan lengkapi formulir pengumpulan. [Kanal dataLearns247](https://www.youtube.com/@datalearns247) · [Formulir pengumpulan](https://forms.gle/Ad56KFrxDQyV74US6)
