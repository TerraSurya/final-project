# Final Project Big Data — Performa IPv4 dan IPv6 dengan RIPE Atlas

**Judul video:** Big Data Analytics: Analisis Latensi dan Packet Loss IPv4 vs IPv6 dari Probe RIPE Atlas di Indonesia

## Tujuan dan cakupan

Bandingkan latensi dan packet loss IPv4 dengan IPv6 dari probe publik di Indonesia menuju layanan K-root. Gunakan analisis deskriptif dengan PySpark dan jalankan notebook dari terminal lewat Google Colab CLI pada runtime CPU.

- Seberapa berbeda p50 dan p95 round-trip time (RTT) kedua protokol pada probe dan jam yang sama?
- Kapan selisih packet loss paling besar, dan berapa banyak pengukuran yang mendukungnya?
- Apakah pola serupa terlihat di berbagai probe? Jika dua protokol pada sebuah probe menggunakan ASN berbeda, tandai kondisi itu saat membahas hasil.

Lingkup kesimpulan adalah jalur ICMP dari probe sampel ke K-root. Endpoint anycast IPv4 dan IPv6 dapat dicapai melalui jalur dan lokasi layanan yang berbeda. Laporkan perbedaan yang teramati sebagai hasil pengukuran, dengan batasan cakupan, pemilihan probe, dan target yang terukur.

## Sumber dan pengambilan data

1. Ambil daftar probe dari API RIPE Atlas dengan `country_code=ID`, ikuti pagination, simpan snapshot dan tanggal pengambilan. Pilih probe publik yang metadata ASN IPv4 dan IPv6-nya tersedia. Simpan ID probe dan kedua ASN untuk pengayaan, serta laporkan bahwa pemilihan didasarkan pada metadata saat pengambilan. [API probe](https://atlas.ripe.net/api/v2/probes/?country_code=ID)
2. Unduh JSON hasil ping pengukuran publik `1001` untuk IPv4 dan `2001` untuk IPv6. Tetapkan periode 30 hari dalam UTC, mulai `2026-11-10T00:00:00Z` inklusif hingga `2026-12-10T00:00:00Z` eksklusif. Uji awal menggunakan probe `6521` pada 9 Desember UTC, karena dua respons JSON untuk sampel itu sudah diperiksa. [Metadata IPv4](https://atlas.ripe.net/api/v2/measurements/1001/) · [Metadata IPv6](https://atlas.ripe.net/api/v2/measurements/2001/) · [Sampel IPv4](https://atlas.ripe.net/api/v2/measurements/1001/results/?start=1796774400&stop=1796860800&probe_ids=6521) · [Sampel IPv6](https://atlas.ripe.net/api/v2/measurements/2001/results/?start=1796774400&stop=1796860800&probe_ids=6521)
3. Unduh dari runtime Colab dalam potongan satu hari dan maksimal 25 ID probe per permintaan dengan waktu tunggu dan percobaan ulang terbatas untuk `429` atau gangguan sementara. Konversi respons ke JSON Lines untuk dibaca Spark. Simpan manifest per batch dengan parameter, waktu pengambilan, status kosong atau berhasil, dan jumlah record. Batch gagal menghentikan hasil final dan bisa diambil ulang. Saring lagi batas akhir periode di Spark agar hasil konsisten meskipun API mengembalikan catatan tepat di perbatasan antarbatch.

## Pemrosesan dan visualisasi

1. **Eksplorasi.** Tampilkan skema, jumlah hasil per protokol, probe dan hari, statistik RTT dan paket, serta nilai kosong dan duplikasi. Sediakan kamus untuk `prb_id`, `msm_id`, `timestamp`, `af`, `sent`, `rcvd`, dan `result[].rtt`. Catat jumlah baris mentah dan lolos di tiap tahap. [Format hasil ping RIPE Atlas](https://atlas.ripe.net/docs/apis/measurement-result-format/version-5000/)
2. **Pembersihan.** Buang duplikasi persis dari batch yang tumpang tindih. Pisahkan kegagalan pengukuran atau nilai paket di luar `0 ≤ rcvd ≤ sent` dan `sent > 0`. Pertahankan timeout yang tercatat sebagai paket terkirim tanpa balasan. Gunakan hanya RTT valid dari balasan unik dan simpan total observasi untuk setiap metrik. Ketiadaan record dihitung sebagai data hilang. Keluarkan alamat IP mentah dari tabel dan artefak publik.
3. **Pengayaan dan pembandingan.** Gabungkan metadata berdasarkan ID probe. Kelompokkan menurut ID probe dan jam UTC, lalu tandai jam yang memiliki hasil valid dari kedua protokol. Gunakan jam berpasangan untuk menghitung `100 × Σ(sent − rcvd) / Σ(sent)` pada tiap protokol. Untuk RTT per probe, gunakan jam berpasangan yang juga memiliki RTT valid pada kedua protokol, lalu hitung p50 dan p95 dari balasan per protokol. Laporkan jumlah jam berpasangan, balasan valid, paket terkirim, dan probe yang masuk analisis. Tampilkan waktu grafik sebagai WIB dengan label yang jelas.
4. **Visualisasi.** Buat grafik distribusi RTT IPv4 dan IPv6, grafik selisih p95 RTT per probe, serta heatmap persentase packet loss menurut hari dan jam WIB untuk kedua protokol. Tandai sel tanpa data dan cantumkan denominasi sampel. Pembersihan, join, dan statistik dikerjakan dengan PySpark. Matplotlib menerima tabel ringkas.

## Eksekusi dan verifikasi lewat Colab CLI

- Buat `analisis_ripe_atlas.ipynb` dengan pengaturan awal `RIPE_MODE=smoke|full`. Letakkan instruksi dan temuan terverifikasi di `README.md`, naskah di `presentasi.md`, serta tabel CSV, grafik PNG, dan manifest di `outputs/`.
- CLI resmi `google-colab-cli` 0.8.1 sudah terpasang. Kode CLI lokal mengonfirmasi subperintah di bawah. Pada pemeriksaan ini sandbox menolak penulisan `~/.config/colab-cli/colab.log`. Saat implementasi, gunakan terminal atau izin eksekusi yang memungkinkan CLI menulis state lokal dan menjangkau layanan Colab. Verifikasi akses akun serta kuota sebelum membuat runtime. [Dokumentasi Google Colab CLI](https://github.com/googlecolab/google-colab-cli)
- Di runtime CPU, periksa versi Python, Java, dan PySpark. Siapkan Java 17 atau 21 dan PySpark 4.1.3 bila diperlukan. Notebook membuat satu arsip artefak di `/content/ripe-atlas-outputs.zip` dengan folder `smoke/` dan `full/`. Lindungi hasil uji awal dari penimpaan dengan menyalin notebook keluaran sebelum eksekusi penuh. [Persyaratan PySpark](https://spark.apache.org/docs/4.1.3/api/python/getting_started/install.html)

```bash
(
set -eu
cd final-project
mkdir -p outputs
colab new -s ripe-atlas
trap 'colab stop -s ripe-atlas' EXIT
colab exec -s ripe-atlas --timeout 600 --env RIPE_MODE=smoke -f analisis_ripe_atlas.ipynb
mv analisis_ripe_atlas_output.ipynb outputs/analisis_ripe_atlas_smoke.ipynb
colab exec -s ripe-atlas --timeout 600 --env RIPE_MODE=full -f analisis_ripe_atlas.ipynb
mv analisis_ripe_atlas_output.ipynb outputs/analisis_ripe_atlas_full.ipynb
colab download -s ripe-atlas /content/ripe-atlas-outputs.zip outputs/ripe-atlas-outputs.zip
)
```

- Jalankan uji awal dulu dan hentikan alur sebelum mode penuh jika gagal. Sel mode penuh menginisialisasi ulang variabel serta Spark dengan input periodenya sendiri. Jika eksekusi notebook gagal, CLI tetap menulis notebook dengan keluaran yang sempat diterima. Tutup hanya sesi proyek saat alur berakhir.
- **Kriteria penerimaan.** Notebook penuh menghasilkan tabel dan grafik dari kedua protokol dan mencatat apakah semua batch berhasil atau kosong. Pengujian memeriksa duplikasi di batas batch, waktu di luar periode, paket hilang 100%, RTT kosong, dan probe-jam yang hanya punya satu protokol. Pastikan loss berada di rentang 0–100%, join metadata tidak menambah baris, serta angka grafik cocok dengan tabel. Jika cakupan tipis, laporkan jumlah pasangan dan batasi klaim pada probe yang teramati.

## Presentasi dan pengumpulan

- Siapkan naskah 12 menit: 2 menit untuk latar belakang dan pertanyaan, 3 menit untuk dataset serta pemrosesan PySpark di Colab, 5 menit untuk grafik dan temuan, dan 2 menit untuk kesimpulan serta batasan.
- Siapkan deskripsi YouTube dengan ringkasan proyek, nama kelompok, kelas, nama anggota, dan `#datalearns247 #belajarbigdata #ngulikbigdata`. Tiap anggota mengunggah video 10–15 menit ke kanal masing-masing sebelum **Minggu, 27 Desember 2026**. Tiap anggota juga berlangganan kanal dataLearns247, mengunggah bukti ke Google Drive, dan melengkapi formulir. [Soal Final Project](https://learn.solusi247.com/lesson/bda301-lesson-1401/) · [Kanal dataLearns247](https://www.youtube.com/@datalearns247) · [Formulir pengumpulan](https://forms.gle/Ad56KFrxDQyV74US6)
