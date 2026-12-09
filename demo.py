"""Demo alur tiga peran dengan batas usia 16 tahun. Jalankan: python demo.py

Dua warga diperiksa pada hari yang sama. Satu berusia tepat 16 tahun hari ini, satu lagi
baru genap 16 tahun besok. Platform meminta usia >= 16, misalnya untuk layanan yang oleh
PP 17/2025 diperlakukan lebih ketat bagi anak di bawah 16 tahun.
"""

from datetime import date

from bukti_usia import Dompet, Pemverifikasi, Penerbit, PenerbitTepercaya, TingkatKepastian

HARI_INI = date(2026, 11, 9)
AMBANG_LAYANAN = 16

WARGA = {
    "Warga A (genap 16 tahun hari ini)": date(2010, 11, 9),
    "Warga B (genap 16 tahun besok)": date(2010, 11, 10),
}


def main() -> None:
    kelurahan = Penerbit("Kelurahan Contoh")
    platform = Pemverifikasi({kelurahan.nama: PenerbitTepercaya(kelurahan.kunci_publik, TingkatKepastian.TINGGI)})

    dompet_warga: dict[str, Dompet] = {}
    for nama, tanggal_lahir in WARGA.items():
        # Penerbit melihat tanggal lahir satu kali, lalu menerbitkan klaim tanpa tanggal itu.
        dompet_warga[nama] = Dompet()
        for klaim in kelurahan.terbitkan_semua(tanggal_lahir, HARI_INI):
            dompet_warga[nama].simpan(klaim)

    for nama, dompet in dompet_warga.items():
        # Pemegang menyerahkan klaim terkecil yang masih memenuhi kebutuhan platform.
        bukti = dompet.pilih(AMBANG_LAYANAN)
        if bukti is None:
            print(f"{nama}: tidak punya klaim usia >= {AMBANG_LAYANAN}; tidak ada data yang dibuka.")
            continue
        hasil = platform.periksa(bukti, AMBANG_LAYANAN, HARI_INI)
        status = "DITERIMA" if hasil.sah else "DITOLAK"
        print(f"{nama}: menyerahkan klaim >= {bukti.klaim.ambang}, {status} ({hasil.alasan})")

    # Kebutuhan 18 tahun: Warga A hanya punya klaim 13 dan 16, jadi tidak ada yang diserahkan.
    if dompet_warga["Warga A (genap 16 tahun hari ini)"].pilih(18) is None:
        print("Warga A untuk layanan usia >= 18: tidak punya klaim yang cukup; tidak ada data yang dibuka.")


if __name__ == "__main__":
    main()
