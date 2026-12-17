import pandas as pd

# 1. TUPLE - Untuk data tetap yang tidak berubah
AKUN_USER = ("faridzaki", "zaki123")
JENIS_TRANSAKSI = ("Pemasukan", "Pengeluaran")
KATEGORI_KEUANGAN = (
    "Gaji / Uang Saku",
    "Makan & Minum",
    "Transportasi",
    "Keperluan Kuliah",
    "Belanja & Hiburan",
    "Lainnya"
)

# 2. LIST - Untuk menyimpan catatan keuangan
list_tanggal = []
list_jenis = []
list_kategori = []
list_nominal = []
list_keterangan = []

# List pilihan kategori (diambil dari Tuple agar bisa ditambah dengan .append)
list_pilihan_kategori = list(KATEGORI_KEUANGAN)

# 3. FUNGSI - Memecah program menjadi subrutin
def format_rupiah(angka=0):
    """Fungsi mengubah angka menjadi format Rupiah"""
    return "Rp " + "{:,}".format(int(angka)).replace(",", ".")

def cek_login(input_user, input_pass):
    """Fungsi untuk mengecek username dan password"""
    if input_user == AKUN_USER[0] and input_pass == AKUN_USER[1]:
        return True
    else:
        return False

def simpan_csv():
    """Fungsi menyimpan List ke file CSV menggunakan Pandas"""
    data_keuangan = {
        "Tanggal": list_tanggal,
        "Jenis": list_jenis,
        "Kategori": list_kategori,
        "Nominal": list_nominal,
        "Keterangan": list_keterangan
    }
    df = pd.DataFrame(data_keuangan)
    df.to_csv("keuangan.csv", index=False)

def baca_csv():
    """Fungsi membaca data dari file CSV ke dalam List"""
    list_tanggal.clear()
    list_jenis.clear()
    list_kategori.clear()
    list_nominal.clear()
    list_keterangan.clear()

    try:
        df = pd.read_csv("keuangan.csv")
        for i in range(len(df)):
            list_tanggal.append(str(df["Tanggal"][i]))
            list_jenis.append(str(df["Jenis"][i]))
            list_kategori.append(str(df["Kategori"][i]))
            list_nominal.append(int(df["Nominal"][i]))
            list_keterangan.append(str(df["Keterangan"][i]))

            # Jika di CSV ada kategori baru, tambahkan ke list_pilihan_kategori
            if str(df["Kategori"][i]) not in list_pilihan_kategori:
                list_pilihan_kategori.append(str(df["Kategori"][i]))
    except:
        # Jika file keuangan.csv belum ada, biarkan list tetap kosong
        pass

# 4. FITUR PROGRAM VERSI TERMINAL
def proses_login():
    """Fungsi login pengguna di terminal"""
    print("=======================================================")
    print("         LOGIN APLIKASI KEUANGAN HARIAN (FINANCEKU)    ")
    print("=======================================================")

    while True:
        username_input = input("Masukkan Username : ")
        password_input = input("Masukkan Password : ")

        if cek_login(username_input, password_input) == True:
            print("Login berhasil! Selamat datang,", username_input)
            return username_input
        else:
            print("Username atau Password salah! Silakan coba lagi.")


def menu_lihat_catatan():
    """Menampilkan & memfilter catatan keuangan menggunakan Pandas DataFrame"""
    baca_csv()

    print("=======================================================")
    print("             DAFTAR CATATAN KEUANGAN HARIAN            ")
    print("=======================================================")

    if len(list_tanggal) == 0:
        print("Belum ada catatan keuangan yang tersimpan.")
        return

    pakai_filter = input("Apakah ingin menggunakan filter? (y/n) : ").lower()

    pilih_jenis = "Semua"
    pilih_kategori = "Semua"
    tgl_mulai = ""
    tgl_selesai = ""
    cari = ""

    if pakai_filter == "y":
        print("--- Pengaturan Filter (Kosongkan/Enter jika tidak dipakai) ---")
        print("Jenis: 1. Pemasukan | 2. Pengeluaran | Enter = Semua")
        in_jenis = input("Pilih Jenis [1/2]              : ")
        if in_jenis == "1":
            pilih_jenis = JENIS_TRANSAKSI[0]
        elif in_jenis == "2":
            pilih_jenis = JENIS_TRANSAKSI[1]

        print("Daftar Kategori:")
        for k in range(len(list_pilihan_kategori)):
            print("  " + str(k + 1) + ". " + list_pilihan_kategori[k])
        in_kat = input("Pilih Nomor Kategori (Enter = Semua) : ")
        if in_kat != "":
            try:
                idx_k = int(in_kat) - 1
                if idx_k >= 0 and idx_k < len(list_pilihan_kategori):
                    pilih_kategori = list_pilihan_kategori[idx_k]
            except:
                pass

        tgl_mulai = input("Tanggal Mulai   (YYYY-MM-DD)   : ")
        tgl_selesai = input("Tanggal Selesai (YYYY-MM-DD)   : ")
        cari = input("Cari Kata Kunci Keterangan     : ").lower()

    # List penampung hasil filter untuk ditampilkan ke Pandas DataFrame
    tampil_no = []
    tampil_tgl = []
    tampil_jenis = []
    tampil_kat = []
    tampil_nom = []
    tampil_ket = []

    total_masuk = 0
    total_keluar = 0

    # Perulangan for untuk memfilter dan menghitung total
    for i in range(len(list_tanggal)):
        if pilih_jenis != "Semua" and list_jenis[i] != pilih_jenis:
            continue
        if pilih_kategori != "Semua" and list_kategori[i] != pilih_kategori:
            continue
        if tgl_mulai != "" and list_tanggal[i] < tgl_mulai:
            continue
        if tgl_selesai != "" and list_tanggal[i] > tgl_selesai:
            continue
        if cari != "" and cari not in list_keterangan[i].lower():
            continue

        # Percabangan if...else & operator += untuk hitung total
        if list_jenis[i] == "Pemasukan":
            total_masuk += list_nominal[i]
        else:
            total_keluar += list_nominal[i]

        tampil_no.append(i + 1)
        tampil_tgl.append(list_tanggal[i])
        tampil_jenis.append(list_jenis[i])
        tampil_kat.append(list_kategori[i])
        tampil_nom.append(format_rupiah(list_nominal[i]))
        tampil_ket.append(list_keterangan[i])

    print("=================== TABEL KEUANGAN ====================")
    if len(tampil_tgl) == 0:
        print("Tidak ada catatan yang cocok dengan filter.")
    else:
        tabel_dict = {
            "No": tampil_no,
            "Tanggal": tampil_tgl,
            "Jenis": tampil_jenis,
            "Kategori": tampil_kat,
            "Nominal": tampil_nom,
            "Keterangan": tampil_ket
        }
        df_tampil = pd.DataFrame(tabel_dict)
        print(df_tampil)

    print("=======================================================")
    print("Total Data Ditampilkan :", len(tampil_tgl), "Transaksi")
    print("Total Uang Masuk       :", format_rupiah(total_masuk))
    print("Total Uang Keluar      :", format_rupiah(total_keluar))
    print("Selisih / Saldo        :", format_rupiah(total_masuk - total_keluar))
    print("=======================================================")


def menu_tambah_kategori():
    """Menambahkan kategori keuangan baru ke dalam List"""
    print("--- TAMBAH KATEGORI KEUANGAN BARU ---")
    print("Kategori saat ini:", list_pilihan_kategori)
    kategori_baru = input("Masukkan Nama Kategori Baru : ")

    # Cek dengan operator 'not in' agar kategori tidak ganda
    if kategori_baru != "" and kategori_baru not in list_pilihan_kategori:
        list_pilihan_kategori.append(kategori_baru)
        print("Kategori '" + kategori_baru + "' berhasil ditambahkan!")
    elif kategori_baru in list_pilihan_kategori:
        print("Kategori '" + kategori_baru + "' sudah ada di daftar.")
    else:
        print("Nama kategori tidak boleh kosong.")


def menu_tambah_catatan():
    """Menambahkan catatan keuangan baru ke dalam List dan CSV"""
    baca_csv()

    print("=======================================================")
    print("               TAMBAH CATATAN KEUANGAN                 ")
    print("=======================================================")

    tanggal = input("Tanggal (YYYY-MM-DD, misal 2026-12-04) : ")

    # Pilih Jenis Transaksi dari Tuple JENIS_TRANSAKSI
    print("Pilih Jenis Transaksi:")
    print("  1.", JENIS_TRANSAKSI[0])
    print("  2.", JENIS_TRANSAKSI[1])
    pilih_jns = input("Masukkan pilihan [1/2] : ")
    if pilih_jns == "1":
        jenis = JENIS_TRANSAKSI[0]
    else:
        jenis = JENIS_TRANSAKSI[1]

    # Pilih Kategori Keuangan dari list_pilihan_kategori
    while True:
        print("Pilih Kategori Keuangan:")
        for i in range(len(list_pilihan_kategori)):
            print("  " + str(i + 1) + ". " + list_pilihan_kategori[i])

        try:
            pilih_kat = int(input("Masukkan nomor kategori : "))
            idx = pilih_kat - 1
            if idx >= 0 and idx < len(list_pilihan_kategori):
                kategori = list_pilihan_kategori[idx]
                break
        except:
            pass
        print("Pilihan kategori tidak valid, silakan pilih lagi.")

    # Input Nominal dengan validasi angka
    try:
        nominal = int(input("Masukkan Nominal Uang (Rp) : "))
    except:
        print("Nominal harus berupa angka! Input dibatalkan.")
        return

    keterangan = input("Masukkan Keterangan        : ")
    if keterangan == "":
        keterangan = "-"

    # Menambahkan data baru ke dalam List dengan .append()
    list_tanggal.append(tanggal)
    list_jenis.append(jenis)
    list_kategori.append(kategori)
    list_nominal.append(nominal)
    list_keterangan.append(keterangan)

    simpan_csv()
    print("Catatan keuangan berhasil disimpan!")


def menu_edit_catatan():
    """Mengubah anggota List catatan keuangan berdasarkan indeks"""
    baca_csv()

    print("=======================================================")
    print("               EDIT CATATAN KEUANGAN                   ")
    print("=======================================================")

    if len(list_tanggal) == 0:
        print("Belum ada data catatan untuk diedit.")
        return

    # Tampilkan daftar catatan beserta nomornya
    for i in range(len(list_tanggal)):
        print(
            str(i + 1) + ". [" + list_tanggal[i] + "] "
            + list_jenis[i] + " | " + list_kategori[i]
            + " | " + format_rupiah(list_nominal[i])
            + " | " + list_keterangan[i]
        )

    try:
        nomor = int(input("Masukkan nomor catatan keuangan yang ingin diedit (0 untuk batal) : "))
    except:
        print("Input harus berupa angka!")
        return

    if nomor == 0:
        print("Edit dibatalkan.")
        return

    indeks = nomor - 1
    if indeks >= 0 and indeks < len(list_tanggal):
        print("--- Kosongkan / tekan Enter jika tidak ingin mengubah bagian tersebut ---")

        # 1. Edit Tanggal
        print("Tanggal lama    :", list_tanggal[indeks])
        tgl_baru = input("Tanggal baru    : ")
        if tgl_baru != "":
            list_tanggal[indeks] = tgl_baru

        # 2. Edit Jenis Transaksi
        print("Jenis lama      :", list_jenis[indeks])
        print("  1.", JENIS_TRANSAKSI[0], "| 2.", JENIS_TRANSAKSI[1])
        jns_baru = input("Jenis baru [1/2]: ")
        if jns_baru == "1":
            list_jenis[indeks] = JENIS_TRANSAKSI[0]
        elif jns_baru == "2":
            list_jenis[indeks] = JENIS_TRANSAKSI[1]

        # 3. Edit Kategori
        print("Kategori lama   :", list_kategori[indeks])
        for k in range(len(list_pilihan_kategori)):
            print("  " + str(k + 1) + ". " + list_pilihan_kategori[k])
        kat_baru = input("Nomor kategori baru : ")
        if kat_baru != "":
            try:
                idx_k = int(kat_baru) - 1
                if idx_k >= 0 and idx_k < len(list_pilihan_kategori):
                    list_kategori[indeks] = list_pilihan_kategori[idx_k]
            except:
                print("Nomor kategori tidak valid, kategori tetap pakai data lama.")

        # 4. Edit Nominal
        print("Nominal lama    :", format_rupiah(list_nominal[indeks]))
        nom_baru = input("Nominal baru    : ")
        if nom_baru != "":
            try:
                list_nominal[indeks] = int(nom_baru)
            except:
                print("Nominal harus angka, nominal tetap pakai data lama.")

        # 5. Edit Keterangan
        print("Keterangan lama :", list_keterangan[indeks])
        ket_baru = input("Keterangan baru : ")
        if ket_baru != "":
            list_keterangan[indeks] = ket_baru

        simpan_csv()
        print("Catatan keuangan nomor", nomor, "berhasil diubah!")
    else:
        print("Nomor catatan tidak ditemukan.")


def menu_hapus_catatan():
    """Menghapus catatan keuangan dari List menggunakan .pop()"""
    baca_csv()

    print("=======================================================")
    print("               HAPUS CATATAN KEUANGAN                  ")
    print("=======================================================")

    if len(list_tanggal) == 0:
        print("Belum ada data catatan untuk dihapus.")
        return

    # Tampilkan daftar catatan beserta nomornya
    for i in range(len(list_tanggal)):
        print(
            str(i + 1) + ". [" + list_tanggal[i] + "] "
            + list_jenis[i] + " | " + list_kategori[i]
            + " | " + format_rupiah(list_nominal[i])
            + " | " + list_keterangan[i]
        )

    try:
        nomor = int(input("Masukkan nomor catatan keuangan yang ingin dihapus (0 untuk batal) : "))
    except:
        print("Input harus berupa angka!")
        return

    if nomor == 0:
        print("Penghapusan dibatalkan.")
        return

    indeks = nomor - 1
    # Menghapus data pada List berdasarkan indeks dengan .pop()
    if indeks >= 0 and indeks < len(list_tanggal):
        list_tanggal.pop(indeks)
        list_jenis.pop(indeks)
        list_kategori.pop(indeks)
        list_nominal.pop(indeks)
        list_keterangan.pop(indeks)
        simpan_csv()
        print("Catatan keuangan nomor", nomor, "berhasil dihapus!")
    else:
        print("Nomor catatan tidak ditemukan.")


def menu_hitung_anggaran():
    """Kalkulator & Simulasi Anggaran Harian"""
    print("=======================================================")
    print("           KALKULATOR & SIMULASI ANGGARAN              ")
    print("=======================================================")

    try:
        # 1. Input Data
        uang_total = int(input("Total Uang Bulanan / Mingguan (Rp)     : "))
        target_tabungan = int(input("Target Tabungan yang Disisihkan (Rp)   : "))
        jumlah_hari = int(input("Target Jumlah Hari Pemakaian (Hari)    : "))
        pengeluaran_harian = int(input("Rencana Pengeluaran per Hari (Rp)      : "))
    except:
        print("Semua input harus berupa angka bulat!")
        return

    if jumlah_hari <= 0:
        print("Jumlah hari harus lebih dari 0!")
        return

    # 2. Perhitungan Operator Aritmatika -, *, //
    uang_siap_pakai = uang_total - target_tabungan
    if uang_siap_pakai < 0:
        uang_siap_pakai = 0

    batas_harian = uang_siap_pakai // jumlah_hari

    # Rumus Keuangan 50% Kebutuhan - 30% Keinginan - 20% Tabungan
    kebutuhan_50 = int(uang_total * 0.50)
    keinginan_30 = int(uang_total * 0.30)
    tabungan_20 = int(uang_total * 0.20)

    # 3. Simulasi Hari dengan Perulangan WHILE & BREAK
    sisa_uang = uang_siap_pakai
    hari_ke = 0
    sim_hari = []
    sim_keluar = []
    sim_sisa = []

    if pengeluaran_harian > 0:
        while sisa_uang >= pengeluaran_harian:
            hari_ke = hari_ke + 1
            sisa_uang = sisa_uang - pengeluaran_harian

            sim_hari.append("Hari ke-" + str(hari_ke))
            sim_keluar.append(format_rupiah(pengeluaran_harian))
            sim_sisa.append(format_rupiah(sisa_uang))

            # Batasi maksimal 365 hari agar tidak infinite loop
            if hari_ke >= 365:
                break

    # 4. Seleksi Kondisi Status Anggaran dengan if...elif...else
    if uang_total <= target_tabungan:
        status_anggaran = "Target tabungan melebihi total uang"
    elif hari_ke >= jumlah_hari:
        status_anggaran = "Aman! Uang cukup untuk " + str(jumlah_hari) + " hari ke depan"
    else:
        status_anggaran = "Boros! Uang akan habis di hari ke-" + str(hari_ke) + " (sebelum " + str(jumlah_hari) + " hari)"

    # Cetak Hasil Perhitungan
    print("================ HASIL HITUNG ANGGARAN ================")
    print("Status Anggaran      :", status_anggaran)
    print("Uang Siap Dipakai    :", format_rupiah(uang_siap_pakai))
    print("Batas Maksimal/Hari  :", format_rupiah(batas_harian))
    print("Uang Bertahan Selama :", hari_ke, "Hari (Sisa akhir:", format_rupiah(sisa_uang) + ")")
    print("-------------------------------------------------------")
    print("Rumus Keuangan 50% - 30% - 20%:")
    print("  50% Kebutuhan Pokok :", format_rupiah(kebutuhan_50))
    print("  30% Keinginan       :", format_rupiah(keinginan_30))
    print("  20% Tabungan Ideal  :", format_rupiah(tabungan_20))
    print("=======================================================")

    if len(sim_hari) > 0:
        tampil_sim = input("Tampilkan tabel simulasi per hari? (y/n) : ").lower()
        if tampil_sim == "y":
            df_simulasi = pd.DataFrame({
                "Hari": sim_hari,
                "Pengeluaran": sim_keluar,
                "Sisa Uang": sim_sisa
            })
            print(df_simulasi)

def menu_laporan_pandas():
    """Menampilkan Laporan Keuangan & Statistik sederhana dengan List & Pandas"""
    baca_csv()

    print("=======================================================")
    print("             LAPORAN KEUANGAN (PANDAS)                 ")
    print("=======================================================")

    if len(list_tanggal) == 0:
        print("Belum ada data keuangan untuk ditampilkan di laporan.")
        return

    # 1. Hitung Rata-rata Pengeluaran Harian pakai for & if
    total_pengeluaran = 0
    list_tanggal_keluar = []

    for i in range(len(list_jenis)):
        if list_jenis[i] == "Pengeluaran":
            total_pengeluaran += list_nominal[i]
            if list_tanggal[i] not in list_tanggal_keluar:
                list_tanggal_keluar.append(list_tanggal[i])

    if len(list_tanggal_keluar) > 0:
        rata_keluar_harian = total_pengeluaran // len(list_tanggal_keluar)
    else:
        rata_keluar_harian = 0

    # 2. Cari Transaksi Terbesar (max) & Terkecil (min) pakai fungsi bawaan
    nilai_max = max(list_nominal)
    nilai_min = min(list_nominal)
    posisi_max = list_nominal.index(nilai_max)
    posisi_min = list_nominal.index(nilai_min)

    print("---------------- RINGKASAN STATISTIK ------------------")
    print("Rata-rata Pengeluaran Harian :", format_rupiah(rata_keluar_harian))
    print(
        "Transaksi Terbesar (Max)     :",
        format_rupiah(nilai_max),
        "| " + list_jenis[posisi_max] + " | " + list_keterangan[posisi_max]
    )
    print(
        "Transaksi Terkecil (Min)     :",
        format_rupiah(nilai_min),
        "| " + list_jenis[posisi_min] + " | " + list_keterangan[posisi_min]
    )

    # 3. Rekap Total per Jenis pakai for & if
    print("---------------- REKAP TOTAL PER JENIS ----------------")
    rekap_jns_nama = []
    rekap_jns_jml = []
    rekap_jns_tot = []

    for jenis_item in JENIS_TRANSAKSI:
        jumlah = 0
        total = 0
        for i in range(len(list_jenis)):
            if list_jenis[i] == jenis_item:
                jumlah += 1
                total += list_nominal[i]
        rekap_jns_nama.append(jenis_item)
        rekap_jns_jml.append(jumlah)
        rekap_jns_tot.append(format_rupiah(total))

    df_rekap_jenis = pd.DataFrame({
        "Jenis": rekap_jns_nama,
        "Jumlah Transaksi": rekap_jns_jml,
        "Total Nominal": rekap_jns_tot
    })
    print(df_rekap_jenis)

    #4. Rekap Total per Kategori pakai for & if
    print("-------------- REKAP TOTAL PER KATEGORI ---------------")
    rekap_kat_nama = []
    rekap_kat_jml = []
    rekap_kat_tot = []

    for kat in list_pilihan_kategori:
        jumlah = 0
        total = 0
        for i in range(len(list_kategori)):
            if list_kategori[i] == kat:
                jumlah += 1
                total += list_nominal[i]
        if jumlah > 0:
            rekap_kat_nama.append(kat)
            rekap_kat_jml.append(jumlah)
            rekap_kat_tot.append(format_rupiah(total))

    df_rekap_kat = pd.DataFrame({
        "Kategori": rekap_kat_nama,
        "Jumlah Transaksi": rekap_kat_jml,
        "Total Nominal": rekap_kat_tot
    })
    print(df_rekap_kat)

    # 5. Tabel Laporan Lengkap dengan Pandas
    print("------------ TABEL LAPORAN LENGKAP PANDAS -------------")
    data_keuangan = {
        "Tanggal": list_tanggal,
        "Jenis": list_jenis,
        "Kategori": list_kategori,
        "Nominal": list_nominal,
        "Keterangan": list_keterangan
    }
    df_laporan = pd.DataFrame(data_keuangan)
    print(df_laporan)
    print("=======================================================")

    # Opsi export/simpan laporan ke file CSV
    export = input("Download / simpan laporan ke 'laporan_keuangan.csv'? (y/n) : ").lower()
    if export == "y":
        df_laporan.to_csv("laporan_keuangan.csv", index=False)
        print("Berhasil! File laporan disimpan sebagai 'laporan_keuangan.csv'.")

def main():
    """Fungsi utama untuk menjalankan menu program"""
    user_aktif = proses_login()
    baca_csv()

    # Perulangan Menu Utama
    while True:
        print("=======================================================")
        print("           MENU UTAMA FINANCEKU       ")
        print("           User Aktif :", user_aktif)
        print("=======================================================")
        print("  1. Lihat & Filter Catatan Keuangan")
        print("  2. Tambah Catatan Keuangan")
        print("  3. Tambah Kategori Keuangan")
        print("  4. Edit Catatan Keuangan")
        print("  5. Hapus Catatan Keuangan")
        print("  6. Hitung Anggaran & Simulasi Harian")
        print("  7. Laporan Keuangan")
        print("  8. Logout / Keluar Program")
        print("=======================================================")

        pilihan = input("Pilih Menu [1-8] : ")

        if pilihan == "1":
            menu_lihat_catatan()
        elif pilihan == "2":
            menu_tambah_catatan()
        elif pilihan == "3":
            menu_tambah_kategori()
        elif pilihan == "4":
            menu_edit_catatan()
        elif pilihan == "5":
            menu_hapus_catatan()
        elif pilihan == "6":
            menu_hitung_anggaran()
        elif pilihan == "7":
            menu_laporan_pandas()
        elif pilihan == "8":
            print("Anda telah logout. Terima kasih telah menggunakan FinanceKu!")
            break
        else:
            print("Pilihan tidak valid! Silakan masukkan angka 1 sampai 8.")

# Memanggil fungsi utama
main()