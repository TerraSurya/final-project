# IPv4 vs IPv6 dari Indonesia ke K-root

**Proyek akhir Big Data Analytics · TI3C**

| Materi | Isi |
| --- | --- |
| [Notebook lengkap](outputs/analisis_ripe_atlas_full.ipynb) | Kode PySpark, hasil eksekusi, tabel, dan grafik |
| [Sumber data RIPE Atlas](data/README.md) | ID pengukuran, [360 tautan API](data/batch.csv), skema, dan kriteria pemilihan probe |
| [Materi presentasi (PDF, 14 halaman)](materi/IPv4-vs-IPv6.pdf) | Pertanyaan, metode, visualisasi, dan ringkasan hasil |

## Apakah IPv4 selalu lebih cepat?

Pada 33 dari 50 titik ukur (*probe*), waktu pulang-pergi paket (RTT) di persentil ke-95 lebih tinggi pada IPv6. **Di 17 titik lainnya, IPv6 justru lebih cepat pada persentil yang sama.** Perbedaan ini penting bagi operator yang ingin menentukan jalur mana yang perlu diperiksa lebih dulu.

Kami membandingkan ping ICMP ke K-root pada **probe dan jam yang sama** selama 10 November–9 Desember 2026 UTC. PySpark memproses 1.081.686 catatan pengukuran. Sebanyak 1.079.227 catatan lolos validasi.

| Metrik | IPv4 | IPv6 |
| --- | ---: | ---: |
| RTT median | 13,11 ms | 18,55 ms |
| RTT persentil ke-95 | 92,73 ms | 174,76 ms |
| Packet loss | 0,678% | 11,410% |
| Paket terkirim | 1.600.123 | 1.602.201 |

[Ringkasan CSV](outputs/full/ringkasan.csv) · [Distribusi RTT](outputs/full/rtt_distribution.png) · [Selisih p95 tiap probe](outputs/full/p95_delta_by_probe.png)

## Kapan selisih packet loss terbesar?

Pada **3 Desember 2026 pukul 04.00 WIB**, 51 probe mencatat 5 paket tanpa balasan dari 2.295 paket IPv4 (0,22%) dan 380 dari 2.288 paket IPv6 (16,61%). Ini selisih terbesar antara kedua protokol dalam satu jam selama periode pengamatan.

![Packet loss per hari dan jam WIB pada IPv4 dan IPv6. Sel abu-abu menandai waktu tanpa data berpasangan.](outputs/full/loss_heatmap.png)

[Data per jam dalam WIB](outputs/full/loss_wib.csv) · [Hasil per probe dan jam dalam UTC](outputs/full/probe_hours.csv) · [Arsip tabel, grafik, dan manifest](outputs/ripe-atlas-outputs.zip)

## Cara membaca hasil

- **Packet loss** mencakup 35.786 pasangan probe dan jam dari 54 probe. Paket yang terkirim tanpa balasan tetap dihitung. Jam tanpa catatan salah satu protokol dikeluarkan.
- **RTT** memerlukan balasan valid dari kedua protokol pada jam yang sama. Sebanyak 50 probe memenuhi syarat ini. Persentil ke-95 adalah ambang waktu yang mencakup sekitar 95% balasan.
- **Cakupan** terbatas pada ping ke K-root dari probe yang diamati. Karena K-root menggunakan anycast, kedua protokol bisa melewati jalur dan mencapai lokasi server yang berbeda. Hasil ini belum mewakili seluruh jaringan Indonesia.

## Menjalankan ulang

1. [Buka notebook sumber di Google Colab](https://colab.research.google.com/github/TerraSurya/final-project/blob/main/analisis_ripe_atlas.ipynb) atau unduh [berkas IPYNB](analisis_ripe_atlas.ipynb). Gunakan runtime CPU dengan Java 17 atau 21. Notebook menyiapkan PySpark 4.1.3.
2. Untuk uji singkat, tambahkan sel berisi `%env RIPE_MODE=smoke` sebelum sel kode pertama. Mode ini memakai probe 6521 pada 9 Desember. Tanpa pengaturan tersebut, notebook menjalankan analisis penuh selama 30 hari.
3. Jalankan semua sel secara berurutan. Unduh `/content/ripe-atlas-outputs.zip` dari panel berkas Colab setelah selesai. [Contoh hasil uji singkat](outputs/analisis_ripe_atlas_smoke.ipynb) tersedia untuk perbandingan.

Untuk menjalankan pengujian lokal, gunakan Python 3.11 atau lebih baru dengan Java dan PySpark sesuai versi di atas, lalu jalankan `python -m unittest test_ripe_atlas` dari direktori utama repo.
