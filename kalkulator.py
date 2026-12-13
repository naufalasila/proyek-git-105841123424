def main():
    print("Kalkulator interaktif")
    while True:
        print("h. Bantuan | 0. Keluar")
        pilihan = input("Pilihan: ").strip().lower()
        if pilihan == "0":
            return
        if pilihan == "h":
            print("Ketik pilihan yang ditampilkan, lalu tekan Enter.")
            continue
        print("Pilihan tidak dikenal.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSesi berakhir.")
