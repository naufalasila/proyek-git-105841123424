from math import isfinite
from operator import add, mul, sub, truediv


OPERASI = {
    "1": ("Tambah", "+", add),
    "2": ("Kurang", "-", sub),
    "3": ("Kali", "*", mul),
    "4": ("Bagi", "/", truediv),
}


def baca_angka(prompt):
    while True:
        try:
            angka = float(input(prompt))
        except ValueError:
            print("Masukan harus berupa angka. Contoh: 2.5")
            continue
        if isfinite(angka):
            return angka
        print("Masukan harus berupa angka berhingga.")


def main():
    print("Kalkulator interaktif")
    riwayat = []
    while True:
        for nomor, (nama, _, _) in OPERASI.items():
            print(f"{nomor}. {nama}")
        print("5. Riwayat | h. Bantuan | 0. Keluar")
        pilihan = input("Pilihan: ").strip().lower()
        if pilihan == "0":
            return
        if pilihan == "h":
            print("Ketik pilihan yang ditampilkan, lalu tekan Enter.")
            continue
        if pilihan == "5":
            if riwayat:
                print("Riwayat perhitungan:", *riwayat, sep="\n")
            else:
                print("Belum ada perhitungan.")
            continue
        if pilihan not in OPERASI:
            print("Pilihan tidak dikenal.")
            continue
        _, simbol, hitung = OPERASI[pilihan]
        a = baca_angka("Angka pertama: ")
        b = baca_angka("Angka kedua: ")
        try:
            hasil = hitung(a, b)
        except ZeroDivisionError:
            print("Pembagi tidak boleh nol.")
            continue
        if not isfinite(hasil):
            print("Hasil di luar jangkauan.")
            continue
        baris = f"{a:g} {simbol} {b:g} = {hasil:g}"
        print(baris)
        riwayat.append(baris)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSesi berakhir.")
