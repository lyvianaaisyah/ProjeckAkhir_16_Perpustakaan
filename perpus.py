import datetime

buku_list = []
buku_masuk = []
buku_keluar = []
buku_kembali = []
buku_hapus = []
blacklist = set()
notifikasi_denda = {}

kategori_set = {
    "Jurnal", "Buku Teks", "Buku Referensi",
    "Majalah", "Koran", "Komik",
    "Skripsi", "Tugas Akhir", "Karya Ilmiah", "Ensiklopedia"
}

admin_accounts = [
    {"email": "admin123@gmail.com", "password": "admin123"}
]

user_accounts = [
    {"email": "user@gmail.com", "password": "user123"}
]

current_user_email = ""
last_book_id = 0

def kotak_menu(judul, menu_list):
    lebar = 42
    print("+" + "="*lebar + "+")
    print("|" + judul.center(lebar) + "|")
    print("+" + "="*lebar + "+")
    for item in menu_list:
        print("| " + item.ljust(lebar - 1) + "|")
    print("+" + "="*lebar + "+")

def normalisasi_email(email):
    email = email.strip().lower()
    if "@" not in email:
        email += "@gmail.com"
    return email

def buat_id_buku():
    global last_book_id
    last_book_id += 1
    return str(last_book_id)

def input_nama(prompt):
    while True:
        nama = input(prompt)
        if nama.replace(" ", "").isalpha():
            return nama
        print("Nama harus huruf!\n")

def input_nim(prompt):
    while True:
        nim = input(prompt)
        if nim.isdigit() and len(nim) == 12:
            return nim
        print("NIM harus 12 angka!\n")

def input_tanggal(prompt):
    while True:
        val = input(prompt)
        if val.lower() == "kembali":
            return "kembali"
        try:
            datetime.datetime.strptime(val, "%d/%m/%Y")
            return val
        except:
            print("Format harus DD/MM/YYYY atau ketik 'kembali'.\n")

def tampil_tabel(buku):
    print("\n" + "-"*72)
    print(f"{'ID':<5} | {'Judul':<20} | {'Kategori':<15} | {'Kondisi':<10} | {'Stok':<4}")
    print("-"*72)
    for b in buku:
        print(f"{b['id']:<5} | {b['judul']:<20} | {b['kategori']:<15} | {b['kondisi']:<10} | {b['stok']:<4}")
    print("-"*72 + "\n")

def garis_rak(judul):
    print("\n" + "="*70)
    print(judul.center(70))
    print("="*70)

def tampil_log(log):
    print("-"*70)
    for k, v in log.items():
        print(f"{k:<12}: {v}")
    print("-"*70)

def cek_data():
    if len(buku_list) == 0:
        print("\nBelum ada buku.\n")
        return False
    return True

def tambah_buku():
    print("\n=== TAMBAH BUKU ===")
    idb = buat_id_buku()
    print("ID Buku:", idb)
    judul = input("Judul Buku: ")
    daftar = list(kategori_set)
    print("\n" + "="*60)
    print("PILIH KATEGORI".center(60))
    print("="*60)
    for i, k in enumerate(daftar, 1):
        print(f"| {i}. {k.ljust(54)} |")
    print("="*60)
    while True:
        pilih = input("Pilih kategori (1-{}): ".format(len(daftar)))
        if pilih.isdigit() and 1 <= int(pilih) <= len(daftar):
            kategori = daftar[int(pilih) - 1]
            break
        print("Input salah.\n")
    while True:
        kondisi = input("Kondisi Buku (Bagus/Rusak): ").capitalize()
        if kondisi in ["Bagus", "Rusak"]:
            break
        print("Hanya boleh 'Bagus' atau 'Rusak'.\n")
    while True:
        stok = input("Stok Buku: ")
        if stok.isdigit() and int(stok) >= 0:
            stok = int(stok)
            break
        print("Stok harus angka >= 0.\n")
    buku = {"id": idb, "judul": judul, "kategori": kategori, "kondisi": kondisi, "stok": stok}
    buku_list.append(buku)
    buku_masuk.append(buku)
    print("\nBuku berhasil ditambahkan!\n")

def hapus_buku():
    if not cek_data():
        return
    print("\n=== HAPUS BUKU ===")
    idb = input("Masukkan ID Buku yang ingin dihapus: ")
    buku = next((b for b in buku_list if b["id"] == idb), None)
    if not buku:
        print("ID buku tidak ditemukan.\n")
        return
    print(f"Judul Buku: {buku['judul']}")
    print("\nPilih penyebab penghapusan:")
    print("1. Buku Rusak")
    print("2. Penyebab lain")
    while True:
        pilih = input("Masukkan pilihan (1/2): ")
        if pilih == "1":
            alasan = "Buku Rusak"
            break
        elif pilih == "2":
            alasan = input("Masukkan komentar penyebab lain: ")
            break
        else:
            print("Input salah.\n")
    konfirmasi = input("Yakin ingin menghapus buku ini? (y/n): ").lower()
    if konfirmasi != "y":
        print("Penghapusan dibatalkan.\n")
        return
    buku_list.remove(buku)
    buku_hapus.append({
        "id": buku["id"],
        "judul": buku["judul"],
        "kategori": buku["kategori"],
        "alasan": alasan
    })
    print("\nBuku berhasil dihapus!\n")

def cari_buku():
    if not cek_data():
        return
    print("\n=== CARI BUKU ===")
    print("1. Berdasarkan ID/Judul")
    print("2. Berdasarkan Kategori")
    print("3. Kembali\n")
    while True:
        pilih = input("Pilih menu: ")
        if pilih == "3":
            return
        if pilih == "1":
            while True:
                key = input("Masukkan ID/Judul (atau 'kembali'): ").lower()
                if key == "kembali":
                    return
                hasil = [b for b in buku_list if b["id"] == key or b["judul"].lower() == key]
                if hasil:
                    tampil_tabel(hasil)
                    return
                print("Tidak ditemukan.\n")
        elif pilih == "2":
            print("Kategori tersedia:", kategori_set)
            while True:
                key = input("Masukkan kategori (atau 'kembali'): ").capitalize()
                if key.lower() == "kembali":
                    return
                hasil = [b for b in buku_list if b["kategori"] == key]
                if hasil:
                    tampil_tabel(hasil)
                    return
                print("Tidak ditemukan.\n")
        else:
            print("Input salah!\n")

def daftar_semua_buku():
    if not cek_data():
        return
    tampil_tabel(buku_list)

def pinjam_buku():
    global current_user_email
    if not cek_data():
        return
    print("\n=== PINJAM BUKU ===")
    nim_check = input_nim("Masukkan NIM Anda: ")
    if nim_check in blacklist:
        print("\nANDA MASUK DAFTAR BLACKLIST! Tidak dapat meminjam buku.\n")
        return
    nim = nim_check
    tersedia = [b for b in buku_list if b["stok"] > 0 and b["kondisi"] == "Bagus"]
    if not tersedia:
        print("Tidak ada buku yang dapat dipinjam.\n")
        return
    tampil_tabel(tersedia)
    while True:
        pilih = input("Pilih ID Buku (atau 'kembali'): ")
        if pilih.lower() == "kembali":
            return
        buku = next((b for b in tersedia if b["id"] == pilih), None)
        if buku:
            break
        print("ID tidak ditemukan.\n")
    nama = input_nama("Nama: ")
    while True:
        tpinjam = input_tanggal("Tanggal Pinjam (DD/MM/YYYY): ")
        if tpinjam != "kembali":
            break
    while True:
        tkembali = input_tanggal("Tanggal Kembali (DD/MM/YYYY): ")
        if tkembali == "kembali":
            continue
        dtp = datetime.datetime.strptime(tpinjam, "%d/%m/%Y")
        dtk = datetime.datetime.strptime(tkembali, "%d/%m/%Y")
        if dtk >= dtp:
            break
        print("Tanggal kembali tidak boleh sebelum tanggal pinjam.\n")
    buku["stok"] -= 1
    log = {"id": buku["id"], "judul": buku["judul"], "nama": nama, "nim": nim, "email": current_user_email,
           "pinjam": tpinjam, "kembali": tkembali, "status": "Dipinjam", "perpanjang": 0}
    buku_keluar.append(log)
    print("\nPeminjaman berhasil!\n")

def pengembalian_buku():
    print("\n=== PENGEMBALIAN BUKU ===")
    idb = input("ID Buku: ")
    for log in buku_keluar:
        if log["id"] == idb and log["status"] == "Dipinjam":
            nama = input_nama("Nama: ")
            nim = input_nim("NIM: ")
            if nim in notifikasi_denda:
                print(f"\nPERINGATAN: Anda memiliki denda Rp{notifikasi_denda[nim]}")
                del notifikasi_denda[nim]
            if nama.lower() != log["nama"].lower() or nim != log["nim"]:
                print("Data peminjam salah.\n")
                return
            while True:
                tgl_pengembalian = input_tanggal("Tanggal Pengembalian (DD/MM/YYYY): ")
                if tgl_pengembalian == "kembali":
                    continue
                dt_pinjam = datetime.datetime.strptime(log["pinjam"], "%d/%m/%Y")
                dt_kembali_user = datetime.datetime.strptime(tgl_pengembalian, "%d/%m/%Y")
                if dt_kembali_user < dt_pinjam:
                    print("Tanggal pengembalian tidak boleh sebelum tanggal pinjam!\n")
                    continue
                break
            log["tgl_pengembalian"] = tgl_pengembalian
            log["status"] = "Proses"
            print("\nPengajuan pengembalian berhasil. Menunggu konfirmasi admin.\n")
            return
    print("Data peminjaman tidak ditemukan.\n")

def perpanjang_masa():
    global current_user_email
    pinjaman = [l for l in buku_keluar if l["email"] == current_user_email and l["status"] == "Dipinjam"]
    if not pinjaman:
        print("\nTidak ada buku yang sedang dipinjam.\n")
        return
    for i, p in enumerate(pinjaman, 1):
        print(f"{i}. {p['judul']} | Kembali: {p['kembali']} | Perpanjang ke-{p['perpanjang']}")
    pilih = input("Pilih nomor buku: ")
    if not pilih.isdigit() or not (1 <= int(pilih) <= len(pinjaman)):
        print("Pilihan salah.\n")
        return
    log = pinjaman[int(pilih) - 1]
    if log["perpanjang"] >= 3:
        print("Batas perpanjangan tercapai.\n")
        return
    konfirmasi = input("Ingin memperpanjang masa pinjam 7 hari? (y/n): ").lower()
    if konfirmasi != "y":
        print("Dibatalkan.\n")
        return
    old = datetime.datetime.strptime(log["kembali"], "%d/%m/%Y")
    newdt = old + datetime.timedelta(days=7)
    log["kembali"] = newdt.strftime("%d/%m/%Y")
    log["perpanjang"] += 1
    print("\nPerpanjangan berhasil! Tanggal kembali baru:", log["kembali"], "\n")

def admin_konfirmasi():
    proses = [l for l in buku_keluar if l["status"] == "Proses"]
    if not proses:
        print("\nTidak ada pengembalian menunggu konfirmasi.\n")
        return
    garis_rak("DAFTAR PENGEMBALIAN (PROSES)")
    print(f"{'No':<4} | {'ID':<5} | {'Judul':<20} | {'Nama':<15} | {'Pengembalian User':<15}")
    print("-"*80)
    for i, p in enumerate(proses, 1):
        print(f"{i:<4} | {p['id']:<5} | {p['judul']:<20} | {p['nama']:<15} | {p['tgl_pengembalian']:<15}")
    print("-"*80)
    pilih = input("Pilih nomor: ")
    if not pilih.isdigit() or not (1 <= int(pilih) <= len(proses)):
        print("Pilihan salah.\n")
        return
    log = proses[int(pilih) - 1]
    garis_rak("DETAIL PENGEMBALIAN")
    tampil_log(log)
    kon = input("Konfirmasi (y/n): ").lower()
    if kon != "y":
        print("Dibatalkan.\n")
        return
    batas = datetime.datetime.strptime(log["kembali"], "%d/%m/%Y")
    tuser = datetime.datetime.strptime(log["tgl_pengembalian"], "%d/%m/%Y")
    denda = 0
    if tuser > batas:
        denda = 25000
    if denda > 0:
        print("\nTERLAMBAT! Denda Rp25.000\n")
    log["status"] = "Dikembalikan"
    log["denda"] = denda
    buku_kembali.append(log)
    if denda > 0:
        notifikasi_denda[log["nim"]] = denda
    for b in buku_list:
        if b["id"] == log["id"]:
            b["stok"] += 1
    print("\nPengembalian dikonfirmasi.\n")

def laporan():
    garis_rak("LAPORAN PERPUSTAKAAN")
    garis_rak("BUKU MASUK")
    if not buku_masuk:
        print("Belum ada buku masuk.")
    else:
        for b in buku_masuk:
            print("-"*72)
            print(f"ID       : {b['id']}")
            print(f"Judul    : {b['judul']}")
            print(f"Kategori : {b['kategori']}")
            print(f"Kondisi  : {b['kondisi']}")
            print(f"Stok     : {b['stok']}")
        print("-"*72)
    garis_rak("BUKU DIPINJAM")
    dipinjam = [x for x in buku_keluar if x["status"] == "Dipinjam"]
    if not dipinjam:
        print("Tidak ada buku dipinjam.")
    else:
        for b in dipinjam:
            print("-"*72)
            print(f"ID       : {b['id']}")
            print(f"Judul    : {b['judul']}")
            print(f"Nama     : {b['nama']}")
            print(f"NIM      : {b['nim']}")
            print(f"Pinjam   : {b['pinjam']}")
            print(f"Kembali  : {b['kembali']}")
        print("-"*72)
    garis_rak("BUKU DIKEMBALIKAN")
    if not buku_kembali:
        print("Belum ada pengembalian.")
    else:
        for b in buku_kembali:
            print("-"*72)
            print(f"ID                   : {b['id']}")
            print(f"Judul                : {b['judul']}")
            print(f"Nama                 : {b['nama']}")
            print(f"NIM                  : {b['nim']}")
            print(f"Pinjam               : {b['pinjam']}")
            print(f"Batas Kembali        : {b['kembali']}")
            print(f"Tgl Kembali User     : {b.get('tgl_pengembalian','-')}")
            print(f"Denda                : Rp{b.get('denda',0)}")
        print("-"*72)
    garis_rak("BUKU DIHAPUS")
    if not buku_hapus:
        print("Belum ada buku dihapus.")
    else:
        for b in buku_hapus:
            print("-"*72)
            print(f"ID       : {b['id']}")
            print(f"Judul    : {b['judul']}")
            print(f"Kategori : {b['kategori']}")
            print(f"Alasan   : {b['alasan']}")
        print("-"*72)
    print()

def menu_blacklist():
    while True:
        kotak_menu("MENU BLACKLIST", [
            "1. Tambah Blacklist NIM",
            "2. Lihat Blacklist",
            "3. Hapus Blacklist",
            "4. Kembali"
        ])
        pilih = input("Pilih: ")
        if pilih == "1":
            nim = input_nim("Masukkan NIM yang ingin diblacklist: ")
            blacklist.add(nim)
            print("NIM berhasil diblacklist!\n")
        elif pilih == "2":
            garis_rak("DAFTAR BLACKLIST")
            if not blacklist:
                print("Belum ada NIM blacklist.")
            else:
                for n in blacklist:
                    print("-"*50)
                    print(f"NIM : {n}")
                print("-"*50)
        elif pilih == "3":
            nim = input_nim("Masukkan NIM yang ingin dihapus: ")
            if nim in blacklist:
                blacklist.remove(nim)
                print("NIM berhasil dihapus!\n")
            else:
                print("NIM tidak ditemukan.\n")
        elif pilih == "4":
            break
        else:
            print("Input salah!\n")

def tambah_admin():
    print("\n=== TAMBAH AKUN ADMIN ===")
    while True:
        email = normalisasi_email(input("Email admin baru: "))
        if any(a["email"] == email for a in admin_accounts):
            print("Email sudah digunakan.\n")
            continue
        break
    while True:
        pw = input("Password admin baru: ")
        if len(pw) < 4:
            print("Password minimal 4 karakter.\n")
            continue
        break
    admin_accounts.append({"email": email, "password": pw})
    print("\nAkun admin berhasil dibuat!\n")

def menu_admin():
    while True:
        kotak_menu("MENU ADMIN", [
            "1. Tambah Buku",
            "2. Cari Buku",
            "3. Daftar Buku",
            "4. Laporan",
            "5. Riwayat Peminjaman",
            "6. Konfirmasi Pengembalian",
            "7. Menu Blacklist",
            "8. Hapus Buku",
            "9. Tambah Akun Admin",
            "10. Keluar"
        ])
        pilih = input("Pilih: ")
        if pilih == "1":
            tambah_buku()
        elif pilih == "2":
            cari_buku()
        elif pilih == "3":
            daftar_semua_buku()
        elif pilih == "4":
            laporan()
        elif pilih == "5":
            garis_rak("RIWAYAT PEMINJAMAN")
            for r in buku_keluar:
                tampil_log(r)
        elif pilih == "6":
            admin_konfirmasi()
        elif pilih == "7":
            menu_blacklist()
        elif pilih == "8":
            hapus_buku()
        elif pilih == "9":
            tambah_admin()
        elif pilih == "10":
            break
        else:
            print("Input salah.\n")

def menu_user():
    while True:
        kotak_menu("MENU USER", [
            "1. Lihat Semua Buku",
            "2. Pinjam Buku",
            "3. Kembalikan Buku",
            "4. Cari Buku",
            "5. Perpanjang Masa",
            "6. Keluar"
        ])
        pilih = input("Pilih: ")
        if pilih == "1":
            daftar_semua_buku()
        elif pilih == "2":
            pinjam_buku()
        elif pilih == "3":
            pengembalian_buku()
        elif pilih == "4":
            cari_buku()
        elif pilih == "5":
            perpanjang_masa()
        elif pilih == "6":
            break
        else:
            print("Input salah.\n")

def login():
    global current_user_email
    while True:
        kotak_menu("MENU UTAMA", [
            "1. Login",
            "2. Buat Akun",
            "3. Keluar"
        ])
        pilih = input("Pilih: ")
        if pilih == "1":
            email = normalisasi_email(input("Email: "))
            pw = input("Password: ")
            admin_valid = any(a["email"] == email and a["password"] == pw for a in admin_accounts)
            if admin_valid:
                print("\nLogin admin berhasil.\n")
                menu_admin()
                continue
            valid_user = any(u["email"] == email and u["password"] == pw for u in user_accounts)
            if valid_user:
                current_user_email = email
                print("\nLogin user berhasil.\n")
                menu_user()
            else:
                print("Email/password salah.\n")
        elif pilih == "2":
            while True:
                email = normalisasi_email(input("Email baru: "))
                if any(u["email"] == email for u in user_accounts):
                    print("Email sudah digunakan.\n")
                    continue
                pw = input("Password baru: ")
                if len(pw) < 4:
                    print("Minimal 4 karakter.\n")
                    continue
                user_accounts.append({"email": email, "password": pw})
                print("Akun berhasil dibuat!\n")
                break
        elif pilih == "3":
            print("Keluar program...")
            break
        else:
            print("Input salah.\n")
login()