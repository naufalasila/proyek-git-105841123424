from operator import add, mul, sub, truediv


OPERASI = {
    "1": ("Tambah", "+", add),
    "2": ("Kurang", "-", sub),
    "3": ("Kali", "*", mul),
    "4": ("Bagi", "/", truediv),
}


def main():
    print("Kalkulator interaktif")
    while True:
        for nomor, (nama, _, _) in OPERASI.items():
            print(f"{nomor}. {nama}")
        print("h. Bantuan | 0. Keluar")
        pilihan = input("Pilihan: ").strip().lower()
        if pilihan == "0":
            return
        if pilihan == "h":
            print("Ketik pilihan yang ditampilkan, lalu tekan Enter.")
            continue
        if pilihan not in OPERASI:
            print("Pilihan tidak dikenal.")
            continue
        _, simbol, hitung = OPERASI[pilihan]
        try:
            a = float(input("Angka pertama: "))
            b = float(input("Angka kedua: "))
        except ValueError:
            print("Masukan harus berupa angka.")
            continue
        try:
            hasil = hitung(a, b)
        except ZeroDivisionError:
            print("Pembagi tidak boleh nol.")
            continue
        print(f"{a:g} {simbol} {b:g} = {hasil:g}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSesi berakhir.")
