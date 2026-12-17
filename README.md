# Bukti Usia: prototipe kedaulatan data dengan tanda tangan digital

![tests](https://github.com/badaruddin-arete/bukti-usia/actions/workflows/tests.yml/badge.svg) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25018289.svg)](https://doi.org/10.5281/zenodo.25018289)

Studi *Value Sensitive Design* tentang verifikasi usia: bagaimana sebuah platform memenuhi kewajiban memverifikasi usia pengguna tanpa mengumpulkan lebih dari yang perlu?

Prototipe ini sengaja kecil. Ia memakai **tanda tangan digital saja**, bukan *zero-knowledge proof* (ZKP), dan keterbatasannya dijelaskan terang di bawah.

## Gagasan

Tiga peran:

| Peran | Contoh | Melihat apa |
|---|---|---|
| Penerbit | kelurahan, kampus | tanggal lahir, satu kali, saat menerbitkan |
| Pemegang | warga | klaim miliknya sendiri |
| Pemverifikasi | platform | hanya klaim "usia ≥ ambang" dan tanda tangannya |

Penerbit menandatangani pernyataan seperti "pemegang berusia sedikitnya 13 tahun". Tanggal lahir tidak ikut dalam klaim, jadi pemverifikasi tidak dapat menerimanya. Pemegang membawa beberapa klaim (13, 16, 18) dan menyerahkan **yang terkecil yang masih cukup**, supaya tidak membuka lebih dari yang diminta.

### Alur

```mermaid
sequenceDiagram
    participant W as Warga (pemegang)
    participant K as Kelurahan (penerbit)
    participant P as Platform (pemverifikasi)
    W->>K: tanggal lahir (satu kali)
    K->>W: klaim "usia ≥ 13 / 16 / 18" bertanda tangan, tanpa tanggal lahir
    P->>W: butuh usia ≥ 16
    W->>P: klaim terkecil yang cukup (16)
    P->>P: periksa tanda tangan, masa berlaku, pencabutan
    P-->>W: diterima atau ditolak, klaim tidak disimpan
```

![Arsitektur Sistem Bukti Usia](docs/arsitektur-bukti-usia.png)

Spesifikasi isi diagram ada di [docs/PANDUAN-VISUAL.md](docs/PANDUAN-VISUAL.md).

## Keputusan desain

| Keputusan | Alasan |
|---|---|
| Klaim hanya memuat ambang, bukan tanggal lahir | Minimisasi data: platform tidak perlu tahu kapan seseorang lahir. |
| Skema klaim menolak bidang tambahan | Tanggal lahir tidak bisa diselundupkan ke dalam klaim. |
| Penerbit menolak menerbitkan klaim yang tidak benar | Klaim bertanda tangan harus jujur pada saat diterbitkan. |
| Pemegang memilih klaim terkecil yang cukup | Menyerahkan "≥ 18" untuk kebutuhan "≥ 13" membuka lebih dari perlu. |
| Klaim berumur pendek (bawaan 30 hari) | Membatasi kerugian bila klaim bocor. |
| Daftar pencabutan dan `koreksi` oleh penerbit | Jalur keberatan: klaim lama dicabut dan diterbitkan ulang dari data yang benar (PP 17/2025 Pasal 22 ayat 3 huruf g). |
| Tingkat kepastian ditetapkan pemverifikasi untuk tiap penerbit | Penerbit tidak bisa menaikkan kepercayaannya sendiri, dan layanan berisiko tinggi dapat menuntut penerbit yang lebih kuat (Pasal 22 ayat 2). |
| Pemverifikasi tidak menyimpan klaim | Selaras dengan ketentuan bahwa data verifikasi dipakai untuk verifikasi saja. |

## Dasar hukum yang dirujuk

Dicocokkan dengan teks resmi pada 9 November 2026: UU 27/2022 dari JDIH Kemenkeu dan PP 17/2025 dari JDIH Komdigi. Kedua salinan berasal dari hasil pindaian, sehingga kutipan tetap sebaiknya dibandingkan dengan lembaran negara.

- **UU 27/2022 (Pelindungan Data Pribadi):** Pasal 16 ayat (2) huruf a (pengumpulan terbatas dan spesifik) dan huruf b (pemrosesan sesuai tujuan); Pasal 25 ayat (2) (data anak wajib disetujui orang tua atau wali); Pasal 6 (hak memperbaiki data yang keliru).
- **PP 17/2025 (PP Tunas):** Pasal 20 ayat (2) (rentang usia 3-5, 6-9, 10-12, 13-15, 16 sampai di bawah 18 tahun); Pasal 22 ayat (3) huruf a (melindungi privasi dan data pribadi), huruf e (data hanya untuk verifikasi usia), huruf f (dihapus setelah tujuan terpenuhi), huruf g (mekanisme keberatan atau koreksi); Pasal 22 ayat (2) (tingkat kepastian sesuai risiko).
- **UU 23/2006 jo. UU 24/2013 (Administrasi Kependudukan):** Pasal 63 ayat (1) (kewajiban KTP-el bagi penduduk berumur 17 tahun atau telah atau pernah kawin). Dicocokkan dengan teks UU 24/2013 dari JDIH Kemenkeu pada 9 Desember 2026.

Prototipe hanya memakai batas 13, 16, dan 18; rentang 3-5, 6-9, dan 10-12 tidak dicakup. Batas 16 tahun mendapat perhatian khusus dalam `demo.py` dan `tests/test_alur.py`, termasuk kasus satu hari sebelum ulang tahun ke-16.

### Paradoks Verifikasi Usia dalam PP Tunas (PP 17/2025)

PP 17/2025 membedakan perlakuan menurut rentang usia anak (Pasal 20 ayat 2), sehingga platform harus mengetahui apakah penggunanya sudah mencapai 13, 16, atau 18 tahun. Cara termudah memenuhinya ialah meminta foto KTP atau tanggal lahir. Di titik ini terjadi ketegangan nilai (*value tension*). Kewajiban melindungi anak mendorong platform mengumpulkan data identitas, sedangkan UU 27/2022 Pasal 16 ayat (2) membatasi pengumpulan pada yang terbatas dan spesifik serta sesuai tujuan. Paradoksnya, perlindungan anak dari eksploitasi data dijalankan dengan meminta data dari kelompok yang datanya paling perlu dilindungi. PP 17/2025 sendiri mengakui ketegangan ini lewat Pasal 22 ayat (3) huruf a, e, dan f, yaitu perlindungan privasi, penggunaan data hanya untuk verifikasi, dan penghapusan setelah tujuan terpenuhi.

**Ketidaksesuaian kelembagaan (*institutional mismatch*).** Instrumen verifikasi yang paling lazim diminta tidak dirancang untuk populasi yang diatur. UU 23/2006 sebagaimana diubah UU 24/2013 tentang Administrasi Kependudukan, Pasal 63 ayat (1), mewajibkan KTP-el hanya bagi penduduk yang telah berumur 17 tahun atau telah atau pernah kawin. Ambang 13 dan 16 tahun jatuh di bawah usia itu, sehingga pengguna pada kedua ambang tersebut pada umumnya belum wajib memiliki KTP-el. Memaksa unggah KTP-el untuk membuktikan ambang 13 atau 16 tahun berakibat dua hal:

1. **Melanggar minimisasi data.** KTP-el memuat NIK, alamat, status perkawinan, dan data lain yang jauh melebihi satu pertanyaan "usia ≥ ambang". Ini bertentangan dengan UU 27/2022 Pasal 16 ayat (2) huruf a dan b.
2. **Mendorong peminjaman identitas orang tua.** Anak yang tidak punya dokumen sendiri hanya dapat lolos dengan memakai KTP-el orang tua. Verifikasi lalu membuktikan usia orang tua, bukan usia anak, dan data pribadi orang dewasa berpindah ke platform tanpa persetujuannya. Poin ini adalah kesimpulan dari struktur insentif, bukan temuan empiris; survei awal di bawah tidak menguji perilaku tersebut.

Klaim berambang meredakan ketegangan itu dengan memisahkan apa yang *dibutuhkan* platform dari apa yang *dimiliki* penerbit. Platform hanya butuh jawaban atas satu pertanyaan, yaitu "apakah usia ≥ 16?". Penerbit yang sudah sah memegang data kependudukan menjawabnya dengan tanda tangan atas pernyataan itu, tanpa tanggal lahir dan tanpa salinan dokumen. Platform tidak pernah memegang dokumen identitas, jadi tidak ada yang perlu dihapus kemudian.

Ketegangan ini diredakan, bukan dihapus:

- Penerbit tetap melihat tanggal lahir, dan prototipe ini tidak mencegahnya mencatat siapa meminta klaim.
- `id_klaim` yang sama dapat dikaitkan antarplatform (tidak ada *unlinkability*).
- Pemegang yang tidak punya klaim 16 secara tidak langsung menunjukkan bahwa ia di bawah 16 tahun.
- Persetujuan orang tua atau wali (UU 27/2022 Pasal 25 ayat 2) tidak dimodelkan sama sekali.

## Keterbatasan

Bagian ini sama pentingnya dengan kodenya.

- **Dapat dikaitkan antarplatform.** Klaim yang sama membawa `id_klaim` yang sama. Dua platform yang menerimanya dapat mencocokkan pengguna. Pendekatan tanda tangan saja tidak mengatasi ini; klaim sekali pakai atau ZKP bisa.
- **Penerbit tetap tahu.** Penerbit melihat tanggal lahir, dan dalam rancangan ini bisa mencatat siapa meminta klaim kapan.
- **Tidak ada pengikatan ke perangkat atau orang.** Klaim bisa dipinjamkan. Prototipe tidak membuktikan bahwa penyaji klaim adalah pemilik klaim.
- **Seluruh klaim terbuka.** Tanda tangan membuktikan keaslian, bukan pengungkapan selektif.
- Penerbit, daftar pencabutan, dan penyimpanan kunci hanya disimulasikan di memori. Ini bukan sistem produksi dan tidak boleh dipakai untuk keputusan tentang orang sungguhan.

Karena itu karya ini berhenti di tanda tangan dan menjadikan ZKP sebagai arah lanjutan, bukan klaim yang sudah dikerjakan.

## Wawancara awal

Kuesioner pilihan ganda lewat WhatsApp, tanpa nama dan sukarela, dijawab 7 orang (4 mahasiswa, semuanya kenalan penyusun). Ini gambaran awal, bukan temuan yang dapat digeneralisasi.

![Matriks Ketegangan Nilai dan Temuan Wawancara Awal](docs/ux-research-value-tension.png)

- 5 dari 7 memilih foto KTP sebagai data yang paling berat diberikan untuk membuktikan usia.
- 5 dari 7 merasa lebih tenang bila cukup menunjukkan "di atas 18" tanpa tanggal lahir; 1 justru kurang percaya.
- Tidak ada yang mempercayai platform untuk menyatakan usia. Dari 6 yang menjawab, 4 memilih orang tua atau diri sendiri, 1 pemerintah, dan 1 sekolah atau kampus.
- Jalur keberatan yang mudah ditemukan adalah kebutuhan yang paling banyak dipilih (4 dari 7).

Temuan ketiga menantang asumsi bahwa satu jenis penerbit, misalnya kelurahan, paling dipercaya. Karena itu pemverifikasi menetapkan tingkat kepastian tiap penerbit sendiri, sehingga pernyataan orang tua dapat diterima untuk layanan berisiko rendah tanpa dianggap setara dengan catatan kependudukan. Temuan keempat melatarbelakangi jalur `koreksi`. Rincian dan keterbatasannya ada di halaman studi.

Catatan metodologi dan ringkasan studi kasus lengkap tersedia pada [Dokumentasi Riset Bukti Usia (Notion)](https://salt-pisces-192.notion.site/Bukti-Usia-Prototipe-Verifikasi-Usia-Berbasis-Tanda-Tangan-Digital-Value-Sensitive-Design-41395901f67181029965e4c77fb54f40?source=copy_link).

## Menjalankan

```bash
pip install -r requirements.txt
python demo.py
python -m pytest
```

`demo.py` memperagakan dua warga pada hari yang sama: satu genap 16 tahun hari ini dan diterima untuk layanan usia ≥ 16, satu lagi baru genap 16 tahun besok sehingga tidak punya klaim yang cukup dan tidak ada data yang dibuka.

36 uji otomatis mencakup penerbitan, batas 16 tahun (tepat pada dan sehari sebelum ulang tahun), penolakan klaim palsu, kedaluwarsa, pencabutan dan koreksi, penerbit tak dikenal, penyamaran dengan kunci lain, tingkat kepastian penerbit, minimisasi, dan keterkaitan klaim antarplatform sebagai keterbatasan yang didokumentasikan.

## Lisensi

Repositori ini berlisensi ganda:

| Cakupan | Lisensi | Berkas |
|---|---|---|
| Kode sumber (`bukti_usia/`, `demo.py`, `tests/`, `requirements.txt`, `.github/workflows/`) | [MIT](LICENSE) | `LICENSE` |
| Dokumentasi dan diagram (`README.md`, `docs/`) | [CC BY 4.0](LICENSE-CONTENT) | `LICENSE-CONTENT` |

Kode boleh dipakai, disalin, diubah, dan disebarkan ulang sesuai syarat MIT. Dokumentasi dan diagram boleh dibagikan dan diadaptasi dengan mencantumkan atribusi kepada M. Badaruddin, memberi tautan ke lisensi, dan menyebut bila ada perubahan. Rujukan peraturan pada bagian Dasar hukum bersumber dari JDIH Kemenkeu dan JDIH Komdigi; salinan pindaiannya tidak didistribusikan ulang di sini. Cara mengutip karya ini ada di `CITATION.cff`.

Karya ini eksplorasi edukatif dan tidak boleh dipakai untuk membuat keputusan tentang orang sungguhan. Catatan ini peringatan penggunaan, bukan syarat tambahan atas kedua lisensi di atas.
