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
    def test_pilihan_salah_lalu_bantuan_dan_keluar(self):
        hasil = sesi("x\n H \n0\n")
        self.assertIn("Pilihan tidak dikenal.", hasil)
        self.assertIn("lalu tekan Enter.", hasil)

    def test_stdin_kosong_mengakhiri_sesi(self):
        self.assertIn("Sesi berakhir.", sesi(""))
