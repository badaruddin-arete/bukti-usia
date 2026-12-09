# Panduan Visual: Diagram Arsitektur Bukti Usia

Dokumen ini menjadi spesifikasi bagi dua gambar di folder `docs/`:

| Berkas | Ukuran | Dipakai di |
|---|---|---|
| `arsitektur-bukti-usia.png` | 1280 × 720 px | `README.md`, subbagian **Alur** |
| `ux-research-value-tension.png` | 1440 × 900 px | artefak penelitian pendamping (matriks ketegangan nilai dan temuan wawancara) |

## Tujuan diagram arsitektur

Memperlihatkan dalam satu pandangan **data apa yang berpindah ke mana**, dan terutama data apa yang tidak pernah sampai ke platform. Pembaca harus bisa melihat bahwa tanggal lahir berhenti di penerbit dan pemegang.

## Kanvas dan ekspor

| Item | Nilai |
|---|---|
| Ukuran gambar | tepat 1280 × 720 px, lanskap, PNG skala 1x (tanpa piksel ganda) |
| Nama berkas | `arsitektur-bukti-usia.png` |
| Latar | `#F8FAFC`, polos, tanpa gradasi |
| Warna | tinta `#0F172A`; biru kepercayaan `#1E3A8A`; hijau privasi `#047857`; merah peringatan data `#B91C1C`; abu-abu `#64748B` |
| Huruf | IBM Plex Sans (cadangan Inter); IBM Plex Mono untuk nama bidang dan kode; judul 28 px, judul kartu 13 px, isi 12 px, catatan 10,5 sampai 11 px |
| Teks alternatif untuk README | "Arsitektur Sistem Bukti Usia" |
| Judul dan subjudul | "Arsitektur Verifikasi Usia Berambang (Ed25519)" dan "Pemisahan Batas Minimisasi Data antara Penerbit, Pemegang, dan Pemverifikasi" |

## Tiga lajur (*swimlane*)

Susun tiga lajur vertikal dari kiri ke kanan, masing-masing satu peran. Beri satu warna lembut yang berbeda per lajur (biru, hijau, abu-abu kebiruan) dan jangan memakai lebih dari tiga warna isi lajur.

| Lajur | Judul | Isi kotak |
|---|---|---|
| Kiri | **Penerbit** (kelurahan, kampus; nama generik) | Menerima tanggal lahir satu kali; Menerbitkan klaim bertanda tangan Ed25519; Kunci publik dan daftar pencabutan (kotak putus-putus, jalur penyiapan kepercayaan) |
| Tengah | **Pemegang** (dompet warga) | Dompet klaim (usia ≥ 13, ≥ 16, ≥ 18); Pemilih klaim terkecil yang cukup |
| Kanan | **Pemverifikasi** (platform digital) | Permintaan layanan (butuh usia ≥ 16); Pemeriksa klaim (tanda tangan Ed25519, masa berlaku, daftar pencabutan, tingkat kepastian penerbit); Keputusan (diterima atau ditolak, klaim langsung dibuang); Penerbit tepercaya (kunci publik dan tingkat kepastian, kotak putus-putus) |

## Panah dan urutannya

Beri nomor pada setiap panah. Panah yang membawa data pribadi memakai garis tebal; panah yang hanya membawa klaim tanpa tanggal lahir memakai garis tipis.

| No. | Dari | Ke | Label | Gaya |
|---|---|---|---|---|
| 1 | Pemegang | Penerbit | tanggal lahir (satu kali) | tebal, merah |
| 2 | Penerbit | Pemegang | klaim ≥ 13 / 16 / 18 bertanda tangan, tanpa tanggal lahir | tipis, hijau |
| 3 | Pemverifikasi | Pemegang | butuh usia ≥ 16 | tipis, abu-abu |
| 4 | Pemegang | Pemverifikasi | klaim terkecil yang cukup (≥ 16) | tipis, hijau |
| 5 | Pemverifikasi | Pemverifikasi | periksa tanda tangan, masa berlaku, pencabutan, tingkat kepastian | tidak digambar sebagai panah melingkar; tampil sebagai "langkah 5" pada kartu Pemeriksa klaim |
| 6 | Pemverifikasi | Pemegang | diterima atau ditolak; klaim tidak disimpan | tipis, abu-abu |
| 7 | Penerbit | Pemverifikasi | kunci publik dan daftar pencabutan (jalur terpisah, di luar permintaan pengguna) | putus-putus, biru; melewati bagian bawah lajur Pemegang |

## Batas kepercayaan

Gambar satu garis putus-putus vertikal tebal (biru) di antara lajur **Pemegang** dan **Pemverifikasi**, turun sampai ke sebuah kotak label di bawah lajur berbunyi:

> **BATAS MINIMISASI DATA (UU PDP Ps. 16)**
> Tanggal Lahir & NIK Berhenti di Sini — Hanya Klaim Berambang yang Melintas

Panah nomor 1 harus tampak berhenti di sisi kiri garis itu. Ini elemen terpenting diagram. Frasa "klaim berambang" dipakai, bukan "klaim boolean", karena klaim juga membawa `id_klaim`, `penerbit`, dan tanggal terbit serta berlaku. Di kiri bawah, satu baris kode menunjukkan isi klaim yang melintas: `Klaim { versi, id_klaim, penerbit, ambang, diterbitkan, berlaku_hingga }`, tanpa tanggal lahir dan tanpa NIK (`bukti_usia/klaim.py`).

## Penanda keterbatasan

Tempelkan tiga catatan kecil berwarna kuning pucat dengan ikon peringatan di dekat elemen terkait:

1. Di lajur Penerbit: "Penerbit tetap mengetahui tanggal lahir dan dapat mencatat permintaan klaim; prototipe tidak mencegahnya".
2. Di lajur Pemegang, dekat dompet: "Klaim bisa dipinjamkan: tidak ada pengikatan ke perangkat atau orang".
3. Di lajur Pemegang, dekat panah 4: "`id_klaim` sama di setiap platform, sehingga dapat dikaitkan (tidak ada *unlinkability*)".

Di bagian bawah gambar, satu paragraf keterbatasan menyebut: simulasi memori; belum mencakup *unlinkability* antarplatform (`id_klaim`) maupun persetujuan orang tua; penerbit tetap tahu tanggal lahir; klaim dapat dipinjamkan; seluruh klaim terbuka; tidak untuk keputusan tentang orang sungguhan.

## Legenda

Letakkan legenda di sudut kanan atas dengan tiga entri: garis tebal merah = membawa data pribadi, garis tipis hijau = klaim tanpa tanggal lahir, garis putus-putus = jalur penyiapan kepercayaan.

## Yang jangan digambar

- Jangan menggambar panah tanggal lahir menuju platform, bahkan dengan tanda silang. Cukup tunjukkan bahwa panah 1 berhenti di penerbit.
- Jangan menambahkan lajur untuk ZKP. ZKP adalah arah lanjutan, bukan bagian dari prototipe, dan bila ingin ditampilkan, taruh sebagai kotak bergaris putus di luar kerangka dengan label "arah lanjutan".
- Jangan memakai logo, lambang instansi, atau nama lembaga nyata. Pakai nama generik seperti "Kelurahan Contoh".

## Artefak pendamping: matriks ketegangan nilai

`ux-research-value-tension.png` (1440 × 900 px, latar `#F8FAFC`, palet dan huruf sama) memakai tiga kolom:

| Kolom | Isi | Sumber di README |
|---|---|---|
| Kiri | Ketegangan nilai dan regulasi: kewajiban melindungi anak (PP 17/2025 Ps. 20 ayat 2 dan Ps. 22), minimisasi data (UU 27/2022 Ps. 16 ayat 2 huruf a dan b), kesenjangan KTP-el di bawah 17 tahun (UU 24/2013 Ps. 63 ayat 1) | "Dasar hukum yang dirujuk" dan "Paradoks Verifikasi Usia" |
| Tengah | Bar proporsi temuan wawancara awal, n = 7, eksploratif dan bukan generalisasi | "Wawancara awal" |
| Kanan | Pemetaan temuan ke keputusan desain dan berkas kode | "Keputusan desain" |

Aturan kejujuran untuk artefak ini:

- Tampilkan penyebut yang benar. Pernyataan "tidak ada yang mempercayai platform" ditulis **0 dari 6 yang menjawab**, bukan 0/7, dengan satu kotak arsir untuk yang tidak menjawab.
- Pernyataan "lebih tenang tanpa tanggal lahir" khusus ambang 18, dan 1 dari 7 justru kurang percaya.
- Tulis sampelnya: 7 orang, 4 mahasiswa, semuanya kenalan penyusun, kuesioner pilihan ganda lewat WhatsApp.
- Dugaan bahwa anak meminjam KTP-el orang tua ditandai sebagai inferensi dari struktur insentif, bukan temuan empiris.
- Pemetaan temuan ke fitur adalah alasan desain, bukan bukti bahwa fitur menjawab kekhawatiran responden.

## Kesesuaian dengan kode

| Elemen diagram | Berkas |
|---|---|
| Penerbit, penandatangan, daftar pencabutan, `koreksi` | `bukti_usia/penerbit.py` |
| Dompet klaim, pemilih klaim terkecil | `bukti_usia/pemegang.py` |
| Daftar penerbit tepercaya, pemeriksa, tingkat kepastian | `bukti_usia/pemverifikasi.py` |
| Bentuk klaim (`extra="forbid"`) dan ambang 13 / 16 / 18 | `bukti_usia/klaim.py` |
