from flask import Flask, render_template, request, redirect, url_for, session, send_file
import pandas as pd

app = Flask(__name__)
app.secret_key = "rahasia_semester_1"

# 1. TUPLE - Untuk data tetap yang tidak berubah (Pertemuan 6)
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


@app.route("/laporan")
def laporan():
    if "username" not in session:
        return redirect(url_for("login"))

    baca_csv()

    # Membentuk Pandas DataFrame dari List
    data_keuangan = {
        "Tanggal": list_tanggal,
        "Jenis": list_jenis,
        "Kategori": list_kategori,
        "Nominal": list_nominal,
        "Keterangan": list_keterangan
    }
    df = pd.DataFrame(data_keuangan)

    ada_data = len(df) > 0
    statistik = {}
    rekap_jenis = []
    rekap_kategori = []
    tabel_laporan = []

    if ada_data:
        # 1. Rata-rata pengeluaran harian menggunakan Pandas
        df_keluar = df[df["Jenis"] == "Pengeluaran"]
        if len(df_keluar) > 0:
            pengeluaran_per_hari = df_keluar.groupby("Tanggal")["Nominal"].sum()
            rata_keluar_harian = int(pengeluaran_per_hari.mean())
            jumlah_hari_keluar = len(pengeluaran_per_hari)
        else:
            rata_keluar_harian = 0
            jumlah_hari_keluar = 0

        # 2. Transaksi terbesar (max) & terkecil (min)
        nilai_max = int(df["Nominal"].max())
        nilai_min = int(df["Nominal"].min())

        baris_max = df[df["Nominal"] == nilai_max].iloc[0]
        baris_min = df[df["Nominal"] == nilai_min].iloc[0]

        # 3. Rekap total per Jenis (Pemasukan & Pengeluaran)
        total_masuk = 0
        total_keluar = 0
        for jenis_item in JENIS_TRANSAKSI:
            df_per_jenis = df[df["Jenis"] == jenis_item]
            jml_trx = len(df_per_jenis)
            tot_nom = int(df_per_jenis["Nominal"].sum())

            if jenis_item == "Pemasukan":
                total_masuk = tot_nom
            else:
                total_keluar = tot_nom

            rekap_jenis.append({
                "jenis": jenis_item,
                "jumlah": jml_trx,
                "total": "{:,}".format(tot_nom).replace(",", ".")
            })

        # 4. Rekap total per Kategori menggunakan Pandas groupby
        grup_kategori = df.groupby("Kategori")["Nominal"].agg(["count", "sum"])
        for nama_kat in grup_kategori.index:
            rekap_kategori.append({
                "kategori": nama_kat,
                "jumlah": int(grup_kategori.loc[nama_kat, "count"]),
                "total": "{:,}".format(int(grup_kategori.loc[nama_kat, "sum"])).replace(",", ".")
            })

        # 5. Menyiapkan Tabel Laporan Lengkap dari DataFrame Pandas
        for i in range(len(df)):
            tabel_laporan.append({
                "no": i + 1,
                "tanggal": df["Tanggal"][i],
                "jenis": df["Jenis"][i],
                "kategori": df["Kategori"][i],
                "nominal": "{:,}".format(int(df["Nominal"][i])).replace(",", "."),
                "keterangan": df["Keterangan"][i]
            })

        saldo_akhir = total_masuk - total_keluar

        statistik = {
            "rata_harian": "{:,}".format(rata_keluar_harian).replace(",", "."),
            "jumlah_hari_keluar": jumlah_hari_keluar,
            "max_nominal": "{:,}".format(nilai_max).replace(",", "."),
            "max_info": str(baris_max["Kategori"]) + " - " + str(baris_max["Keterangan"]),
            "max_jenis": str(baris_max["Jenis"]),
            "min_nominal": "{:,}".format(nilai_min).replace(",", "."),
            "min_info": str(baris_min["Kategori"]) + " - " + str(baris_min["Keterangan"]),
            "min_jenis": str(baris_min["Jenis"]),
            "total_transaksi": len(df),
            "saldo_akhir": "{:,}".format(saldo_akhir).replace(",", "."),
            "saldo_angka": saldo_akhir
        }

    return render_template(
        "laporan.html",
        username=session["username"],
        ada_data=ada_data,
        statistik=statistik,
        rekap_jenis=rekap_jenis,
        rekap_kategori=rekap_kategori,
        tabel_laporan=tabel_laporan
    )


@app.route("/download-csv")
def download_csv():
    if "username" not in session:
        return redirect(url_for("login"))

    baca_csv()
    simpan_csv()
    return send_file("keuangan.csv", as_attachment=True, download_name="laporan_keuangan.csv")


@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True, port=5001)
