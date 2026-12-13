from pathlib import Path
import subprocess
import sys
import unittest


def sesi(masukan):
    return subprocess.run(
        [sys.executable, str(Path(__file__).with_name("kalkulator.py"))],
        input=masukan, capture_output=True, text=True, timeout=5, check=True,
    ).stdout


class UjiMenu(unittest.TestCase):
    def test_tambah_dan_kurang(self):
        hasil = sesi("1\n-2\n3\n2\n7\n10\n0\n")
        self.assertIn("-2 + 3 = 1", hasil)
        self.assertIn("7 - 10 = -3", hasil)

    def test_pilihan_salah_lalu_bantuan_dan_keluar(self):
        hasil = sesi("x\n H \n0\n")
        self.assertIn("Pilihan tidak dikenal.", hasil)
        self.assertIn("lalu tekan Enter.", hasil)

    def test_stdin_kosong_mengakhiri_sesi(self):
        self.assertIn("Sesi berakhir.", sesi(""))

    def test_kali_bagi_dan_pemulihan_setelah_pembagi_nol(self):
        hasil = sesi("3\n6\n4\n4\n1\n0\n4\n9\n2\n0\n")
        self.assertIn("6 * 4 = 24", hasil)
        self.assertIn("Pembagi tidak boleh nol.", hasil)
        self.assertIn("9 / 2 = 4.5", hasil)

    def test_hanya_operand_salah_yang_diminta_ulang(self):
        hasil = sesi("1\n5\n\nteks\nnan\ninf\n2.5\n0\n")
        self.assertEqual(hasil.count("Angka pertama: "), 1)
        self.assertEqual(hasil.count("Angka kedua: "), 5)
        self.assertIn("5 + 2.5 = 7.5", hasil)

    def test_hasil_di_luar_jangkauan(self):
        hasil = sesi("3\n1e308\n1e308\n0\n")
        self.assertIn("Hasil di luar jangkauan.", hasil)
        self.assertNotIn("= inf", hasil)

    def test_riwayat_hanya_mencatat_hasil_sukses_secara_berurutan(self):
        hasil = sesi("5\n1\n2\n3\n4\n9\n0\n3\n4\n6\n5\n0\n")
        self.assertIn("Belum ada perhitungan.", hasil)
        daftar = hasil.split("Riwayat perhitungan:\n")[1].split("1. Tambah")[0]
        self.assertEqual(daftar.splitlines(), ["2 + 3 = 5", "4 * 6 = 24"])
