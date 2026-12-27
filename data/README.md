# Sumber data RIPE Atlas

[Notebook dengan hasil](../outputs/analisis_ripe_atlas_full.ipynb) · [Presentasi](../materi/IPv4-vs-IPv6.pdf) · [Kembali ke ringkasan](../README.md)

Kami menggunakan dua pengukuran ping ICMP publik RIPE Atlas menuju K-root. Setiap baris mewakili satu pengukuran dari satu probe dan bisa mencakup beberapa paket.

| Protokol | Pengukuran RIPE Atlas | Contoh JSON untuk probe 6521, 9 Desember UTC | Baris mentah selama 30 hari |
| --- | --- | --- | ---: |
| IPv4 | [1001](https://atlas.ripe.net/measurements/1001/) | [Hasil ping IPv4](https://atlas.ripe.net/api/v2/measurements/1001/results/?start=1796774400&stop=1796860800&probe_ids=6521&format=json) | 544.583 |
| IPv6 | [2001](https://atlas.ripe.net/measurements/2001/) | [Hasil ping IPv6](https://atlas.ripe.net/api/v2/measurements/2001/results/?start=1796774400&stop=1796860800&probe_ids=6521&format=json) | 537.103 |

## Menelusuri data asli

Buka [indeks 360 permintaan API](batch.csv), pilih tanggal dan ID pengukuran, lalu buka alamat pada kolom `url`. Setiap permintaan mencakup satu hari UTC dan maksimal 25 probe. Indeks mengikuti [manifest pengambilan](../outputs/full/manifest.json) yang mencatat ID probe, batas waktu, status, dan jumlah baris. Data mentah tetap tersedia melalui API. Repo menyimpan hasil agregasi tanpa alamat IP mentah.

- **Periode** dimulai 10 November 2026 pukul 00.00 UTC dan berakhir tepat sebelum 10 Desember 2026 pukul 00.00 UTC. Saat memeriksa respons API, gunakan `start <= timestamp < stop` agar catatan di batas hari hanya dihitung sekali.
- **Pemilihan probe** menggunakan [metadata Indonesia](https://atlas.ripe.net/api/v2/probes/?country_code=ID). Pada 10 Desember 2026, 129 probe publik memiliki informasi ASN untuk kedua protokol. Daftar probe aktif dapat berubah. Gunakan [salinan metadata saat pengambilan](../outputs/full/probes.json) dan indeks di atas untuk menelusuri sampel asli.
- **Validasi** menyisihkan 2.459 baris dari 1.081.686 pengukuran. Tidak ada duplikat. [Laporan audit](../outputs/full/audit.json) mencatat jumlah baris pada setiap tahap.

## Kolom yang digunakan

| Kolom | Makna |
| --- | --- |
| `prb_id` | ID titik ukur |
| `msm_id`, `af` | ID pengukuran dan versi IP (4 atau 6) |
| `timestamp` | Waktu pengukuran dalam detik sejak epoch Unix |
| `sent`, `rcvd` | Jumlah paket terkirim dan balasan yang diterima |
| `result[].rtt`, `result[].dup` | Waktu pulang-pergi dalam milidetik dan penanda balasan duplikat |
| `asn_v4`, `asn_v6` | Nomor sistem otonom dari metadata probe |

[Dokumentasi format hasil RIPE Atlas](https://atlas.ripe.net/docs/apis/measurement-result-format/version-5000/)

## Memeriksa angka presentasi

| Hasil | Data pendukung |
| --- | --- |
| Packet loss agregat | [Jumlah paket per probe dan jam](../outputs/full/probe_hours.csv) dan [ringkasan](../outputs/full/ringkasan.csv) |
| Distribusi RTT | [Histogram per 10 ms](../outputs/full/histogram_rtt.csv) |
| Perbandingan p95 | [RTT tiap probe dan ASN](../outputs/full/rtt_per_probe.csv) |
| Selisih packet loss per jam | [Agregat dalam WIB](../outputs/full/loss_wib.csv) |

Hitung packet loss per protokol dengan rumus `100 × (total terkirim − total diterima) / total terkirim`. Untuk RTT, notebook memakai `percentile_approx` pada balasan valid dari jam berpasangan. Penghitungan ulang persentil memerlukan data balasan asli karena histogram sudah mengelompokkan nilainya.
