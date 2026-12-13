# Kalkulator interaktif

Proyek individu Praktikum 8 Git dan GitHub.

Penulis: Naufal Asila

NIM: 105841123424

## Tujuan

Pilih operasi dari menu terminal, masukkan dua angka, lalu lihat hasilnya.
Riwayat hanya disimpan selama sesi berjalan, bukan ke file.

## Cara menjalankan

Proyek menggunakan Python 3.6 atau lebih baru untuk program utama.
Untuk menjalankan program dan pengujiannya, gunakan Python 3.7 atau lebih
baru. Tidak perlu memasang paket tambahan. Dari folder proyek:

```powershell
python kalkulator.py
```

Pilih `1` untuk tambah, `2` untuk kurang, `3` untuk kali, atau `4` untuk
bagi. Ketik `5` untuk riwayat, `h` untuk bantuan, dan `0` untuk keluar.
Gunakan titik untuk desimal, misalnya `2.5`. Jika satu operand tidak valid,
program hanya meminta ulang operand itu. Pembagian nol dan hasil di luar
jangkauan dilaporkan tanpa masuk ke riwayat.

Contoh: masukkan `1`, `2`, `3`, masing-masing diikuti Enter. Program
menampilkan `2 + 3 = 5`. Pilih `5` untuk melihat hasil itu di riwayat.

## Pengujian

```powershell
python -m unittest -v
```

Pengujian menjalankan program sebagai pengguna terminal: pilihan salah,
akhir input, empat operasi, pembagi nol, input tidak valid, hasil di luar
jangkauan, dan urutan riwayat.

Proyek ini dikembangkan melalui Issue dan Pull Request dengan pendampingan
GitHub Copilot. Review berupa komentar mandiri, bukan approval pihak lain.
