from flask import Flask, render_template, request, redirect, url_for, session
import pandas as pd

app = Flask(__name__)
app.secret_key = "rahasia_semester_1"

# 1. TUPLE - Untuk data tetap yang tidak berubah (Pertemuan 6)
AKUN_USER = ("faridngentod", "zaki123")
JENIS_TRANSAKSI = ("Pemasukan", "Pengeluaran")
KATEGORI_KEUANGAN = (
    "Gaji / Uang Saku",
    "Makan & Minum",
    "Transportasi",
    "Keperluan Kuliah",
    "Belanja & Hiburan",
    "Lainnya"
)

# 2. LIST - Untuk menyimpan catatan keuangan (Pertemuan 6 Hal. 22)
list_tanggal = []
list_jenis = []
list_kategori = []
list_nominal = []
list_keterangan = []

# List pilihan kategori (diambil dari Tuple KATEGORI_KEUANGAN agar bisa ditambah dengan .append)
list_pilihan_kategori = list(KATEGORI_KEUANGAN)

# 3. FUNGSI - Memecah program menjadi subrutin (Pertemuan 9)
def cek_login(input_user, input_pass):
    """Fungsi untuk mengecek username dan password (Pertemuan 4 & 9)"""
    if input_user == AKUN_USER[0] and input_pass == AKUN_USER[1]:
        return True
    else:
        return False


def simpan_csv():
    """Fungsi menyimpan List ke file CSV dengan Pandas (Pertemuan 7 Hal. 19)"""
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

            # Jika di CSV ada kategori baru yang belum ada di list_pilihan_kategori, tambahkan
            if str(df["Kategori"][i]) not in list_pilihan_kategori:
                list_pilihan_kategori.append(str(df["Kategori"][i]))
    except:
        # Jika file keuangan.csv belum ada, biarkan list tetap kosong
        pass


# 4. ROUTE HALAMAN WEB FLASK
@app.route("/")
def index():
    if "username" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    pesan_error = ""

    if request.method == "POST":
        username_input = request.form["username"]
        password_input = request.form["password"]

        if cek_login(username_input, password_input) == True:
            session["username"] = username_input
            return redirect(url_for("dashboard"))
        else:
            pesan_error = "Username atau Password salah! Silakan coba lagi."

    return render_template("login.html", pesan_error=pesan_error)


@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect(url_for("login"))

    return render_template("dashboard.html", username=session["username"])


@app.route("/catat-keuangan")
def catat_keuangan():
    if "username" not in session:
        return redirect(url_for("login"))

    baca_csv()

    # Mengambil input filter dari halaman web
    pilih_jenis = request.args.get("jenis", "Semua")
    pilih_kategori = request.args.get("kategori", "Semua")
    tgl_mulai = request.args.get("tgl_mulai", "")
    tgl_selesai = request.args.get("tgl_selesai", "")
    cari = request.args.get("q", "").lower()

    data_tampil = []
    total_masuk = 0
    total_keluar = 0

    # Perulangan for untuk memfilter dan menghitung total (Pertemuan 5)
    for i in range(len(list_tanggal)):
        # Filter berdasarkan Jenis Transaksi
        if pilih_jenis != "Semua" and list_jenis[i] != pilih_jenis:
            continue

        # Filter berdasarkan Kategori
        if pilih_kategori != "Semua" and list_kategori[i] != pilih_kategori:
            continue

        # Filter berdasarkan Rentang Tanggal (Pertemuan 3 Hal. 29: Operator < dan >)
        if tgl_mulai != "" and list_tanggal[i] < tgl_mulai:
            continue
        if tgl_selesai != "" and list_tanggal[i] > tgl_selesai:
            continue

        # Filter berdasarkan kata kunci pencarian
        if cari != "" and cari not in list_keterangan[i].lower():
            continue

        # Percabangan if...else & operator += untuk hitung total (Pertemuan 3 & 4)
        if list_jenis[i] == "Pemasukan":
            total_masuk += list_nominal[i]
        else:
            total_keluar += list_nominal[i]

        # Menambahkan data ke list yang akan ditampilkan di tabel
        baris = {
            "indeks": i,
            "tanggal": list_tanggal[i],
            "jenis": list_jenis[i],
            "kategori": list_kategori[i],
            "nominal": "{:,}".format(list_nominal[i]).replace(",", "."),
            "keterangan": list_keterangan[i]
        }
        data_tampil.append(baris)

    return render_template(
        "catat_keuangan.html",
        username=session["username"],
        jenis_transaksi=JENIS_TRANSAKSI,
        kategori_keuangan=list_pilihan_kategori,
        catatan_list=data_tampil,
        jumlah_data=len(data_tampil),
        total_masuk="{:,}".format(total_masuk).replace(",", "."),
        total_keluar="{:,}".format(total_keluar).replace(",", "."),
        pilih_jenis=pilih_jenis,
        pilih_kategori=pilih_kategori,
        tgl_mulai=tgl_mulai,
        tgl_selesai=tgl_selesai,
        cari=cari
    )


@app.route("/tambah-catatan", methods=["GET", "POST"])
def tambah_catatan():
    if "username" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        baca_csv()

        # Mengambil data dari form input
        tanggal = request.form["tanggal"]
        jenis = request.form["jenis"]
        kategori = request.form["kategori"]
        nominal = int(request.form["nominal"])
        keterangan = request.form["keterangan"]

        # Menambahkan data baru ke dalam List dengan .append()
        list_tanggal.append(tanggal)
        list_jenis.append(jenis)
        list_kategori.append(kategori)
        list_nominal.append(nominal)
        list_keterangan.append(keterangan)

        simpan_csv()
        return redirect(url_for("catat_keuangan"))

    return render_template(
        "tambah_catatan.html",
        username=session["username"],
        kategori_keuangan=list_pilihan_kategori
    )


@app.route("/tambah-kategori", methods=["POST"])
def tambah_kategori():
    if "username" not in session:
        return {"status": "unauthorized"}, 401

    kategori_baru = request.form.get("kategori_baru", "").strip()

    # Cek dengan operator 'not in' agar kategori tidak ganda
    if kategori_baru != "" and kategori_baru not in list_pilihan_kategori:
        list_pilihan_kategori.append(kategori_baru)

    return {"status": "ok", "kategori": kategori_baru}

@app.route("/hapus-catatan/<int:indeks>", methods=["POST"])
def hapus_catatan(indeks):
    if "username" not in session:
        return redirect(url_for("login"))

    baca_csv()

    # Menghapus data pada List berdasarkan indeks dengan .pop() (Pertemuan 6 Hal. 9)
    if indeks >= 0 and indeks < len(list_tanggal):
        list_tanggal.pop(indeks)
        list_jenis.pop(indeks)
        list_kategori.pop(indeks)
        list_nominal.pop(indeks)
        list_keterangan.pop(indeks)
        simpan_csv()

    return redirect(url_for("catat_keuangan"))


@app.route("/hitung-anggaran", methods=["GET", "POST"])
def hitung_anggaran():
    if "username" not in session:
        return redirect(url_for("login"))

    sudah_hitung = False
    hasil = {}
    riwayat_simulasi = []

    if request.method == "POST":
        sudah_hitung = True

        # 1. Input Data dari Form
        uang_total = int(request.form["uang_total"])
        target_tabungan = int(request.form["target_tabungan"])
        jumlah_hari = int(request.form["jumlah_hari"])
        pengeluaran_harian = int(request.form["pengeluaran_harian"])

        # 2. Perhitungan Operator Aritmatika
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

        if pengeluaran_harian > 0:
            while sisa_uang >= pengeluaran_harian:
                hari_ke = hari_ke + 1
                sisa_uang = sisa_uang - pengeluaran_harian

                riwayat_simulasi.append({
                    "hari": hari_ke,
                    "keluar": "{:,}".format(pengeluaran_harian).replace(",", "."),
                    "sisa": "{:,}".format(sisa_uang).replace(",", ".")
                })

                # Batasi maksimal 365 hari agar tidak infinite loop
                if hari_ke >= 365:
                    break

        # 4. Seleksi Kondisi Status Anggaran dengan if elif else
        if uang_total <= target_tabungan:
            status_anggaran = "Target tabungan melebihi total uang"
            warna_status = "merah"
        elif hari_ke >= jumlah_hari:
            status_anggaran = "Aman! Uang cukup untuk " + str(jumlah_hari) + " hari ke depan"
            warna_status = "hijau"
        else:
            status_anggaran = "Boros! Uang akan habis di hari ke-" + str(hari_ke) + " (sebelum " + str(jumlah_hari) + " hari)"
            warna_status = "merah"

        hasil = {
            "uang_total_input": uang_total,
            "target_tabungan_input": target_tabungan,
            "jumlah_hari_input": jumlah_hari,
            "pengeluaran_harian_input": pengeluaran_harian,
            "uang_total": "{:,}".format(uang_total).replace(",", "."),
            "target_tabungan": "{:,}".format(target_tabungan).replace(",", "."),
            "jumlah_hari": jumlah_hari,
            "pengeluaran_harian": "{:,}".format(pengeluaran_harian).replace(",", "."),
            "uang_siap_pakai": "{:,}".format(uang_siap_pakai).replace(",", "."),
            "batas_harian": "{:,}".format(batas_harian).replace(",", "."),
            "kebutuhan_50": "{:,}".format(kebutuhan_50).replace(",", "."),
            "keinginan_30": "{:,}".format(keinginan_30).replace(",", "."),
            "tabungan_20": "{:,}".format(tabungan_20).replace(",", "."),
            "hari_bertahan": hari_ke,
            "sisa_akhir": "{:,}".format(sisa_uang).replace(",", "."),
            "status_anggaran": status_anggaran,
            "warna_status": warna_status
        }

    return render_template(
        "hitung_anggaran.html",
        username=session["username"],
        sudah_hitung=sudah_hitung,
        hasil=hasil,
        riwayat_simulasi=riwayat_simulasi
    )

@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True, port=5001)
