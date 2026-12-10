# Daftar Revisi Paper FinanceKu (`.docx`)

Dokumen ini berisi **daftar bagian yang salah / belum sesuai** pada file paper `.docx` dibandingkan dengan kode aplikasi web **FinanceKu** saat ini, lengkap dengan **kata/kalimat penggantinya** per halaman agar mudah direvisi.

---

### 1. Halaman 2 — KATA PENGANTAR
- **Paragraf 2**
  - **Salah:** `"...memantau saldo, mengelola kategori transaksi, menyusun anggaran, serta melihat laporan keuangan."`
  - **Ganti menjadi:** `"...mencatat pemasukan dan pengeluaran beserta kategorinya, menyusun dan mensimulasikan anggaran harian, serta melihat laporan keuangan."`
- **Paragraf 3**
  - **Salah:** `"SQLite digunakan sebagai media penyimpanan data transaksi, sedangkan Pandas membantu pengolahan serta penyajian laporan."`
  - **Ganti menjadi:** `"File CSV digunakan sebagai media penyimpanan data transaksi, sedangkan Pandas membantu penyimpanan, pengolahan, serta penyajian laporan."`

---

### 2. Halaman 3 — DAFTAR ISI
- **BAB II TINJAUAN PUSTAKA > 2.3**
  - **Salah:** `2.3 SQLite`
  - **Ganti menjadi:** `2.3 CSV (Comma-Separated Values)`
- **Catatan Nomor Halaman:** Perbarui nomor halaman di Daftar Isi setelah revisi selesai (contoh: di Daftar Isi tertulis BAB I di halaman 5, padahal aslinya mulai di halaman 4).

---

### 3. Halaman 4–6 — BAB I PENDAHULUAN
- **Halaman 4 — 1.1 Latar Belakang (Paragraf 4)**
  - **Salah:** `"SQLite digunakan untuk menyimpan data transaksi..."`
  - **Ganti menjadi:** `"File CSV digunakan untuk menyimpan data transaksi..."`
- **Halaman 5 — 1.2 Maksud dan Tujuan Penelitian**
  - **Poin 4 — Salah:** `"Menyediakan riwayat transaksi yang dapat ditampilkan, difilter, diurutkan, dan dihapus."`
  - **Ganti menjadi:** `"Menyediakan riwayat transaksi yang dapat ditampilkan, difilter (berdasarkan jenis, kategori, rentang tanggal, dan pencarian keterangan), serta dihapus."`
  - **Poin 5 — Salah:** `"Mengelompokkan transaksi berdasarkan kategori serta menampilkan jumlah transaksi dan total nominal."`
  - **Ganti menjadi:** `"Menyediakan pilihan kategori transaksi serta menampilkan rekap jumlah transaksi dan total nominal per kategori pada halaman laporan."`
  - **Poin 6 — Tambahkan:** `"Membantu pengguna menyusun anggaran, target tabungan, batas pengeluaran harian, simulasi pembagian anggaran 50/30/20, serta simulasi ketahanan uang harian."`
- **Halaman 5–6 — 1.3 Ruang Lingkup**
  - **Poin 3 — Salah:** `"...termasuk fitur filter, pengurutan, dan penghapusan data."`
  - **Ganti menjadi:** `"...termasuk fitur filter (jenis, kategori, rentang tanggal kalender, dan pencarian keterangan) serta penghapusan data."`
  - **Poin 6 — Tambahkan:** `"Penerapan simulasi pembagian anggaran dengan metode 50/30/20 serta simulasi ketahanan uang harian berdasarkan rencana pengeluaran per hari."`
  - **Poin 7 — Salah:** `"Penyajian ringkasan pemasukan, pengeluaran, saldo, dan status keuangan."`
  - **Ganti menjadi:** `"Penyajian ringkasan total transaksi, total uang masuk, total uang keluar, saldo akhir, serta statistik keuangan."`

---

### 4. Halaman 7–8 — BAB II TINJAUAN PUSTAKA
- **Halaman 7 — 2.1 Bahasa Pemrograman Python (Kalimat terakhir)**
  - **Salah:** `"...serta menghubungkan proses backend dengan basis data."`
  - **Ganti menjadi:** `"...serta menghubungkan proses backend dengan file penyimpanan CSV."`
- **Halaman 8 — 2.3 SQLite**
  - **Salah:** Judul `2.3 SQLite` beserta seluruh paragraf penjelasan SQLite.
  - **Ganti menjadi:** Judul **`2.3 CSV (Comma-Separated Values)`**, dengan isi:
    > *"CSV (Comma-Separated Values) merupakan format file teks sederhana yang menyimpan data dalam bentuk tabel baris dan kolom yang dipisahkan oleh tanda koma. Format CSV bersifat ringan, mudah diolah menggunakan Python dan Pandas, serta dapat dibuka langsung melalui Microsoft Excel. Pada aplikasi Finance Ku, file CSV digunakan untuk menyimpan catatan transaksi secara permanen tanpa memerlukan server basis data terpisah."*

---

### 5. Halaman 9–10 — BAB III METODOLOGI PENELITIAN
- **Halaman 9 — 3.1 Metode Pengembangan Program**
  - **Paragraf pengantar — Salah:** `"...integrasi antarmuka dengan backend dan basis data, kemudian pengujian fitur."`
  - **Ganti menjadi:** `"...integrasi antarmuka dengan backend dan file penyimpanan CSV, kemudian pengujian fitur."`
  - **Poin 1 — Salah:** `"...input transaksi, riwayat, kategori, anggaran, ringkasan, laporan, dan autentikasi pengguna."`
  - **Ganti menjadi:** `"...autentikasi pengguna, catat keuangan (riwayat, filter, tambah transaksi & kategori baru), hitung anggaran, dan laporan."`
  - **Poin 4 — Salah:** `"Integrasi basis data: menghubungkan aplikasi dengan SQLite untuk menyimpan dan mengambil data transaksi."`
  - **Ganti menjadi:** `"Integrasi penyimpanan data: menghubungkan aplikasi dengan file CSV menggunakan Pandas untuk menyimpan dan membaca data transaksi."`
- **Halaman 10 — 3.2 Metode Pengumpulan Data**
  - **Poin 1 — Salah:** `"...dokumentasi Python, Flask, SQLite, dan Pandas..."`
  - **Ganti menjadi:** `"...dokumentasi Python, Flask, Pandas, dan format file CSV..."`
- **Halaman 10 — 3.3 Perangkat yang Digunakan**
  - **Poin 3 — Salah:** `"3. Basis data: SQLite."`
  - **Ganti menjadi:** `"3. Media penyimpanan data: File CSV."`

---

### 6. Halaman 11–12 — BAB IV (4.1 Gambaran Umum & 4.2 Fitur dan Struktur Program)
- **Halaman 11 — 4.1 Gambaran Umum Aplikasi (Paragraf 2)**
  - **Salah:** `"Data transaksi disimpan menggunakan SQLite, sedangkan Pandas digunakan untuk membantu pengolahan data dan penyajian laporan. Informasi pada ringkasan meliputi total pemasukan, total pengeluaran, saldo, dan status keuangan."`
  - **Ganti menjadi:** `"Data transaksi disimpan menggunakan struktur data List Python dan file CSV, sedangkan Pandas digunakan untuk menyimpan data ke CSV, mengolah statistik, dan menyajikan laporan keuangan."`
- **Halaman 11–12 — 4.2 Fitur dan Struktur Program**
  - **Poin 1 (Catat Keuangan) & Poin 2 (Riwayat Harian) — Perlu Digabung:**
    - Di aplikasi saat ini, **Riwayat Harian digabungkan ke dalam menu Catat Keuangan**
    - **Ganti menjadi:**
      > *"1. Catat Keuangan & Riwayat Harian: Menampilkan 3 kartu ringkasan (total catatan, total uang masuk, total uang keluar), fitur filter (jenis transaksi, kategori, rentang tanggal dengan kalender interaktif, dan pencarian keterangan), serta tabel lengkap riwayat transaksi beserta tombol hapus. Untuk menambah transaksi baru, pengguna menekan tombol Tambah Catatan Keuangan menuju halaman formulir yang dilengkapi tombol `+` untuk menambah kategori baru."*
  - **Poin 3 (Kategori) — HAPUS sebagai menu terpisah:**
    - Halaman/menu Kategori terpisah sudah dihilangkan. Rekap transaksi per kategori sudah langsung ditampilkan pada halaman **Laporan**.
  - **Poin 4 (Hitung Anggaran) — Lengkapi:**
    - Tambahkan penjelasan bahwa selain batas pengeluaran harian dan rumus 50/30/20, fitur ini memiliki **Simulasi Pengeluaran Harian** (menghitung berapa hari uang dapat bertahan, tabel simulasi sisa uang per hari, serta status anggaran: *Aman*, *Boros*, atau *Target tabungan melebihi total uang*).
  - **Poin 5 (Laporan) — Lengkapi:**
    - Jelaskan bahwa halaman Laporan menggunakan Pandas DataFrame untuk menampilkan **Rata-rata Pengeluaran Harian**, **Transaksi Terbesar (`max`)**, **Transaksi Terkecil (`min`)**, **Rekap Total per Jenis beserta Saldo Akhir**, **Rekap Total per Kategori**, **Tabel Laporan Lengkap**, dan tombol **Download Laporan CSV**.
  - **Paragraf terakhir 4.2 (Halaman 12) — Salah:** `"...pengelolaan basis data SQLite..."`
    - **Ganti menjadi:** `"...pengelolaan penyimpanan file CSV..."`

---

### 7. Halaman 12 — BAB IV (4.3 Proses Kerja Aplikasi)
- **Poin 3 — Salah:** `"...mengakses halaman ringkasan dan menu fitur yang tersedia."`
  - **Ganti menjadi:** `"...mengakses halaman dashboard dan menu fitur yang tersedia."`
- **Poin 4 — Salah:** `"Pengguna memilih menu Catat Keuangan untuk memasukkan tanggal, jenis transaksi, kategori, nominal, dan keterangan."`
  - **Ganti menjadi:** `"Pengguna memilih menu Catat Keuangan untuk melihat tabel riwayat dan filter transaksi, lalu menekan tombol Tambah Catatan Keuangan untuk membuka halaman formulir input (tanggal, jenis transaksi, kategori, nominal, dan keterangan)."`
- **Poin 6 — Salah:** `"Data transaksi yang valid diproses dan disimpan ke basis data SQLite."`
  - **Ganti menjadi:** `"Data transaksi yang valid ditambahkan ke dalam List Python lalu disimpan ke file CSV menggunakan Pandas."`
- **Poin 7 — Salah:** `"Data tersimpan dapat ditampilkan kembali melalui menu Riwayat Harian dan dikelompokkan pada menu Kategori."`
  - **Ganti menjadi:** `"Data tersimpan langsung ditampilkan pada tabel di menu Catat Keuangan dan dapat difilter (berdasarkan jenis, kategori, rentang tanggal, atau kata kunci) maupun dihapus."`
- **Poin 8 — Lengkapi:** `"Pengguna dapat membuka menu Hitung Anggaran untuk menghitung batas pengeluaran harian, pembagian rumus 50/30/20, serta simulasi berapa hari uang bertahan berdasarkan rencana pengeluaran harian."`
- **Poin 9 — Lengkapi:** `"Data transaksi diolah menggunakan Pandas pada menu Laporan untuk menyajikan statistik (rata-rata pengeluaran harian, max, min), rekap per jenis dan kategori, tabel laporan lengkap, serta dapat diunduh dalam format CSV."`

---

### 8. Halaman 13 — BAB IV (4.4 Penerapan Konsep Dasar Pemrograman)
- **Poin 3 (Percabangan) — Salah:**
  - Kalimat bold `"Contohnya Jika saldo mencukupi untuk melakukan pengeluaran, transaksi dapat diproses, Jika saldo tida mencukupi, program akan menampilkan pemberitahuan bahwa saldo tidak cukup"` **tidak sesuai dengan kode** (dan ada typo kata *"tida"*).
  - **Ganti menjadi:** *"Contoh penerapannya pada kode adalah validasi kecocokan username dan password saat login (`if...else`), penyaringan data filter catatan (`if...continue`), pemisahan penjumlahan Pemasukan dan Pengeluaran (`if...else`), serta penentuan status simulasi anggaran (`if...elif...else`: Aman, Boros, atau Target tabungan melebihi total uang)."*
- **Poin 5 (Perulangan) — Lengkapi:**
  - Tambahkan bahwa aplikasi menggunakan **`for`** untuk membaca, memfilter, dan menjumlahkan data pada List transaksi, serta menggunakan **`while` dan `break`** untuk simulasi pengurangan sisa uang per hari pada fitur Hitung Anggaran.
- **Poin 6 — Salah:** `"6. Database SQLite digunakan untuk menyimpan transaksi secara terstruktur..."`
  - **Ganti menjadi:** **`"6. List dan Tuple"`**: *"Tuple digunakan untuk menyimpan data tetap yang tidak berubah, sedangkan List digunakan untuk menampung data transaksi sebelum disimpan ke file CSV."*

---

### 9. Halaman 14–15 — BAB IV (4.5 Alur Pengolahan & 4.6 Hasil Pengembangan)
- **Halaman 14 — 4.5 Alur Pengolahan Transaksi dan Anggaran**
  - **Paragraf 1 — Salah:** `"Data transaksi disimpan ke SQLite..."`
  - **Ganti menjadi:** `"Data transaksi disimpan ke dalam List Python dan file CSV..."`
  - **Bagian Anggaran — Tambahkan 1 paragraf singkat:** Selain menghitung batas harian (`Uang Siap Pakai // Jumlah Hari`) dan metode 50/30/20, program juga menerima input **Rencana Pengeluaran per Hari** untuk menjalankan **simulasi hari** dengan perulangan `while` guna mengetahui berapa hari uang dapat bertahan beserta status anggarannya.
- **Halaman 15 — 4.6 Hasil Pengembangan**
  - **Paragraf 1 — Salah:** `"...pengelompokan kategori... Integrasi Python, Flask, HTML, CSS, JavaScript, SQLite, dan Pandas..."`
  - **Ganti menjadi:** `"...rekap kategori pada laporan... Integrasi Python, Flask, HTML, CSS, JavaScript, CSV, dan Pandas..."`

---

### 10. Halaman 16 — BAB V KESIMPULAN DAN SARAN
- **5.1 Kesimpulan (Paragraf 1)**
  - **Salah:** `"...SQLite sebagai media penyimpanan data..."`
  - **Ganti menjadi:** `"...file CSV sebagai media penyimpanan data..."`
- **5.1 Kesimpulan (Paragraf 3)**
  - **Salah:** `"...riwayat transaksi, pengelompokan kategori, perhitungan anggaran, laporan, dan ringkasan keuangan... autentikasi, dan penyimpanan basis data."`
  - **Ganti menjadi:** `"...catat keuangan beserta riwayat dan filter rentang tanggal, hitung anggaran (rumus 50/30/20 dan simulasi hari), serta laporan keuangan Pandas beserta ekspor CSV... List dan Tuple, pengolahan data Pandas, autentikasi session, dan penyimpanan file CSV."`
