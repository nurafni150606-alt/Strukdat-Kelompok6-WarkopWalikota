# STRUKTUR DATA KELOMPOK 6 - WARKOP WALIKOTA
# Afni: Modul 1 (Linked List) + 3A (Stack) | Rina: Modul 2 (Deque) + 3B (DLL)
# Farha: Modul 4 (Shell Sort + laporan file) + program utama

# ===== MODUL 1: SINGLY LINKED LIST MENU (Afni) =====
class AfniMenu:
    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode, self.nama, self.kategori, self.harga, self.stok = kode, nama, kategori, harga, stok
        self.next = None

class AfniKatalog:
    def __init__(self):
        self.head = None
    def afni_tambah(self, kode, nama, kategori, harga, stok):
        baru = AfniMenu(kode, nama, kategori, harga, stok)
        baru.next = self.head
        self.head = baru
        return
        p = self.head
        while p.next is not None:      # jalan ke node terakhir
            p = p.next
        p.next = baru
    def afni_cari(self, kode):
        p = self.head
        while p is not None and p.kode != kode:
            p = p.next
        return p
    def afni_tampil(self):
        p = self.head
        while p is not None:
            if p.stok > 0:
                print(p.kode, "|", p.nama, "|", p.kategori, "| Rp", p.harga, "| stok", p.stok)
            p = p.next
    def afni_total_aset(self):
        total, p = 0, self.head
        while p is not None:
            total, p = total + p.harga * p.stok, p.next
        return total

# ===== MODUL 3A: STACK UNDO (Afni) =====
class AfniItem:
    def __init__(self, menu, jumlah):
        self.menu, self.jumlah, self.next = menu, jumlah, None

class AfniStack:
    def __init__(self):
        self.top = None
    def afni_push(self, menu, jumlah):
        baru = AfniItem(menu, jumlah)
        baru.next = self.top           # node baru menunjuk top lama
        self.top = baru                # top pindah ke node baru
    def afni_pop(self):
        item = self.top
        if item is not None:
            self.top = item.next       # top turun satu
        return item
        
   # ===== MODUL 4: SHELL SORT & LAPORAN (Farha) =====
def farha_ke_array(head):
    data, p = [], head
    while p is not None:
        data.append(p)
        p = p.next
    return data

def farha_shell_sort(data, mode):
    gap = len(data) // 2
    while gap > 0:
        for i in range(gap, len(data)):
            temp, j = data[i], i
            while j >= gap and ((mode == "harga" and data[j - gap].harga > temp.harga) or
                                (mode == "omzet" and data[j - gap].total < temp.total)):
                data[j] = data[j - gap]    # geser sejauh gap
                j -= gap
            data[j] = temp
        print("Gap", gap, ":", [x.harga if mode == "harga" else x.total for x in data])
        gap //= 2
    return data

def farha_tutup_kasir(riwayat, katalog):
    teks, omzet = "LAPORAN WARKOP WALIKOTA (omzet terbesar)\n", 0
    for s in farha_shell_sort(farha_ke_array(riwayat.head), "omzet"):
        teks += "Struk #" + str(s.nomor) + " = Rp " + str(s.total) + "\n"
        omzet += s.total
    teks += "Total omzet: Rp " + str(omzet) + "\nSisa aset: Rp " + str(katalog.afni_total_aset()) + "\n"
    print(teks)
    with open("laporan_warkop_walikota.txt", "w") as f:
        f.write(teks)

