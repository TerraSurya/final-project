# Temuan RIPE Atlas (full)

Analisis mencakup 54 probe dan 35,786 jam-probe berpasangan. Jumlah record dalam input 1,081,686; setelah pembersihan 1,079,227.

- RTT IPv4 p50 **13.11 ms**, p95 **92.73 ms** (n=1,430,757 balasan).
  RTT IPv6 p50 **18.55 ms**, p95 **174.76 ms** (n=1,419,393 balasan).
- Packet loss IPv4 **0.678%** dari 1,600,123 paket; IPv6 **11.410%**
  dari 1,602,201 paket. Selisih absolut terbesar terjadi pada 2026-12-03 pukul
  04.00 WIB. IPv4 0.22% dari 2,295 paket dan IPv6
  16.61% dari 2,288 paket, pada 51 probe berpasangan.
- Selisih p95 per probe tersedia untuk 50 probe. IPv6 lebih tinggi pada 33
  probe dan lebih rendah pada 17 probe. ASN IPv4 dan IPv6 berbeda pada
  3 probe dalam snapshot metadata. Detail setiap probe tersedia di rtt_per_probe.csv.

Interpretasi terbatas pada pengukuran ICMP ke K-root dan ketersediaan kedua protokol pada sampel.
Perbedaan jalur, ASN, dan instance anycast dapat ikut menjelaskan selisih.
