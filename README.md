# Strukdat-Kelompok6-WarkopWalikota

# Warkop Walikota: Sistem Kasir dan Antrean Dapur (CLI)

Proyek Akhir Mata Kuliah Struktur Data (Python), *Kelompok 6*.

Aplikasi kasir dan manajemen antrean dapur berbasis terminal, dibangun dengan Python OOP (class dan Node) tanpa import, dict, set, sort(), atau sorted().

## Pembagian Tugas (3 Anggota)

| Anggota | Peran | Modul | Awalan class/method |
|---|---|---|---|
| Nur Afni | Katalog & Undo | Modul 1 (Linked List Menu) dan Modul 3A (Stack Undo) | Afni / afni_ |
| Rina Vermita | Dapur & Riwayat Struk | Modul 2 (Queue Dapur) dan Modul 3B (Doubly Linked List) | Rina / rina_ |
| Farha Alhabsyi | Analitik & Laporan | Modul 4 (Sorting Manual dan File I/O) | Farha / farha_ |

## Spesifikasi Varian Kelompok 6

| Modul | Ketentuan |
|---|---|
| 1. Katalog Menu | Circular Singly Linked List, count_nodes(), dan pencarian menu termahal |
| 2. Antrean Dapur | Pesanan yang seluruh itemnya Makanan diproses setelah pesanan Minuman selesai |
| 3. Undo & Struk | Stack manual (push/pop) dan Doubly Linked List (prev/next) |
| 4. Sorting | Bubble Sort (menu nama Z-A) dan Selection Sort (omzet terbesar) |

## Data Menu Awal

| Kode | Nama Menu | Kategori | Harga | Stok |
|---|---|---|---|---|
| 104 | Kopi Susu Gula Aren | Minuman | Rp 15.000 | 10 |
| 102 | Es Teh Tarik | Minuman | Rp 12.000 | 8 |
| 107 | Pisang Epe Cokelat Keju | Makanan | Rp 18.000 | 5 |
| 101 | Jalangkote (isi 3) | Makanan | Rp 10.000 | 12 |

## Cara Menjalankan

```bash
python warkop_walikota.py
