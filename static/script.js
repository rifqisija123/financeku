// Fungsi untuk membuka / menutup sidebar pada layar mobile & tablet
function toggleSidebar() {
    var sidebar = document.getElementById('appSidebar');
    var overlay = document.getElementById('sidebarOverlay');

    if (sidebar) {
        sidebar.classList.toggle('open');
    }
    if (overlay) {
        overlay.classList.toggle('active');
    }
}

// Fungsi untuk menampilkan halaman penuh Form Tambah Catatan Keuangan
function bukaHalamanTambah() {
    var viewDaftar = document.getElementById('viewDaftarCatatan');
    var viewForm = document.getElementById('viewFormTambah');
    if (viewDaftar && viewForm) {
        viewDaftar.style.display = 'none';
        viewForm.style.display = 'block';
    }
}

// Fungsi untuk kembali ke halaman Daftar Catatan Keuangan
function tutupHalamanTambah() {
    var viewDaftar = document.getElementById('viewDaftarCatatan');
    var viewForm = document.getElementById('viewFormTambah');
    if (viewDaftar && viewForm) {
        viewForm.style.display = 'none';
        viewDaftar.style.display = 'block';
    }
}

// MODAL TAMBAH KATEGORI BARU (TANPA REFRESH HALAMAN)
function bukaModalKategori() {
    var modal = document.getElementById("modalTambahKategori");
    var input = document.getElementById("input_kategori_baru");
    if (modal) {
        modal.classList.add("show");
        if (input) {
            input.value = "";
            setTimeout(function() { input.focus(); }, 50);
        }
    }
}

function tutupModalKategori() {
    var modal = document.getElementById("modalTambahKategori");
    if (modal) {
        modal.classList.remove("show");
    }
}

function simpanKategoriBaru(event) {
    // Mencegah halaman /tambah-catatan ter-refresh
    event.preventDefault();

    var input = document.getElementById("input_kategori_baru");
    var select = document.getElementById("input_kategori");
    if (!input || !select) return;

    var namaBaru = input.value.trim();
    if (namaBaru === "") return;

    // Cek apakah kategori sudah ada di dalam dropdown
    var sudahAda = false;
    for (var i = 0; i < select.options.length; i++) {
        if (select.options[i].value.toLowerCase() === namaBaru.toLowerCase()) {
            sudahAda = true;
            select.value = select.options[i].value;
            break;
        }
    }

    // Jika belum ada, tambahkan ke dropdown & pilih otomatis
    if (!sudahAda) {
        var optionBaru = document.createElement("option");
        optionBaru.value = namaBaru;
        optionBaru.textContent = namaBaru;
        select.appendChild(optionBaru);
        select.value = namaBaru;
    }

    // Kirim juga ke backend Flask di belakang layar tanpa me-refresh halaman
    var formData = new FormData();
    formData.append("kategori_baru", namaBaru);
    fetch("/tambah-kategori", {
        method: "POST",
        body: formData
    }).catch(function() {});

    tutupModalKategori();
}

// KALENDER FILTER RENTANG TANGGAL
var namaBulanSingkat = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"];
var sekarang = new Date();
var bulanTampil = sekarang.getMonth();
var tahunTampil = sekarang.getFullYear();

// Status interaksi drag / pilih rentang tanggal
var sedangDragTanggal = false;
var sedangPilihTanggalKedua = false;
var titikAwalYMD = "";

function formatYMD(tahun, bulan, hari) {
    var m = String(bulan + 1).padStart(2, "0");
    var d = String(hari).padStart(2, "0");
    return tahun + "-" + m + "-" + d;
}

function formatTeksTanggal(ymd) {
    if (!ymd) return "";
    var bagian = ymd.split("-");
    var thn = bagian[0];
    var bln = parseInt(bagian[1], 10) - 1;
    var hri = parseInt(bagian[2], 10);
    return hri + " " + namaBulanSingkat[bln] + " " + thn;
}

function perbaruiLabelInputRentang() {
    var inputMulai = document.getElementById("tgl_mulai");
    var inputSelesai = document.getElementById("tgl_selesai");
    var label = document.getElementById("dateRangeLabel");
    var hint = document.getElementById("drFooterHint");
    if (!inputMulai || !inputSelesai || !label) return;

    var mulai = inputMulai.value;
    var selesai = inputSelesai.value;

    if (mulai && selesai) {
        if (mulai === selesai) {
            label.textContent = formatTeksTanggal(mulai);
        } else {
            label.textContent = formatTeksTanggal(mulai) + " - " + formatTeksTanggal(selesai);
        }
        label.classList.add("has-value");
        if (hint) {
            hint.textContent = sedangPilihTanggalKedua ? "Geser & klik tgl akhir" : "Rentang dipilih";
        }
    } else if (mulai) {
        label.textContent = formatTeksTanggal(mulai) + " - ...";
        label.classList.add("has-value");
        if (hint) hint.textContent = "Pilih tanggal akhir";
    } else {
        label.textContent = "Semua Tanggal";
        label.classList.remove("has-value");
        if (hint) hint.textContent = "Pilih rentang";
    }
}

// Memperbarui warna blok rentang secara instan
function updateHighlightRentang() {
    var inputMulai = document.getElementById("tgl_mulai");
    var inputSelesai = document.getElementById("tgl_selesai");
    var mulai = inputMulai ? inputMulai.value : "";
    var selesai = inputSelesai ? inputSelesai.value : "";

    var semuaTombolHari = document.querySelectorAll(".dr-day[data-ymd]");
    for (var i = 0; i < semuaTombolHari.length; i++) {
        var btn = semuaTombolHari[i];
        var ymd = btn.getAttribute("data-ymd");

        btn.classList.remove("dr-day-start", "dr-day-end", "dr-day-in-range");

        if (mulai && selesai) {
            if (ymd === mulai && ymd === selesai) {
                btn.classList.add("dr-day-start", "dr-day-end");
            } else if (ymd === mulai) {
                btn.classList.add("dr-day-start");
            } else if (ymd === selesai) {
                btn.classList.add("dr-day-end");
            } else if (ymd > mulai && ymd < selesai) {
                btn.classList.add("dr-day-in-range");
            }
        } else if (mulai && ymd === mulai) {
            btn.classList.add("dr-day-start", "dr-day-end");
        }
    }
}

function toggleKalenderRentang() {
    var popup = document.getElementById("dateRangePopup");
    if (!popup) return;
    popup.classList.toggle("show");
    if (popup.classList.contains("show")) {
        renderKalenderRentang();
    }
}

function geserBulanKalender(langkah) {
    bulanTampil += langkah;
    if (bulanTampil < 0) {
        bulanTampil = 11;
        tahunTampil -= 1;
    } else if (bulanTampil > 11) {
        bulanTampil = 0;
        tahunTampil += 1;
    }
    renderKalenderRentang();
}

function ubahBulanKalender() {
    var selectBulan = document.getElementById("drMonthSelect");
    if (selectBulan) {
        bulanTampil = parseInt(selectBulan.value, 10);
        renderKalenderRentang();
    }
}

function ubahTahunKalender() {
    var inputTahun = document.getElementById("drYearInput");
    if (inputTahun) {
        var thnBaru = parseInt(inputTahun.value, 10);
        if (!isNaN(thnBaru) && thnBaru >= 1900 && thnBaru <= 2100) {
            tahunTampil = thnBaru;
            renderKalenderRentang();
        }
    }
}

function mulaiPilihAtauDrag(ymdKlik) {
    var inputMulai = document.getElementById("tgl_mulai");
    var inputSelesai = document.getElementById("tgl_selesai");
    if (!inputMulai || !inputSelesai) return;

    // Jika sedang memilih tanggal kedua, kunci pilihan & tutup kalender
    if (sedangPilihTanggalKedua) {
        if (ymdKlik < titikAwalYMD) {
            inputMulai.value = ymdKlik;
            inputSelesai.value = titikAwalYMD;
        } else {
            inputMulai.value = titikAwalYMD;
            inputSelesai.value = ymdKlik;
        }
        sedangPilihTanggalKedua = false;
        sedangDragTanggal = false;
        perbaruiLabelInputRentang();
        updateHighlightRentang();

        var popup = document.getElementById("dateRangePopup");
        if (popup) {
            popup.classList.remove("show");
        }
        return;
    }

    // Mulai pilihan baru
    sedangDragTanggal = true;
    sedangPilihTanggalKedua = true;
    titikAwalYMD = ymdKlik;
    inputMulai.value = ymdKlik;
    inputSelesai.value = ymdKlik;

    perbaruiLabelInputRentang();
    updateHighlightRentang();
}

function geserDiAtasTanggal(ymdHover) {
    if (!sedangDragTanggal && !sedangPilihTanggalKedua) return;

    var inputMulai = document.getElementById("tgl_mulai");
    var inputSelesai = document.getElementById("tgl_selesai");
    if (!inputMulai || !inputSelesai || !titikAwalYMD) return;

    if (ymdHover < titikAwalYMD) {
        inputMulai.value = ymdHover;
        inputSelesai.value = titikAwalYMD;
    } else {
        inputMulai.value = titikAwalYMD;
        inputSelesai.value = ymdHover;
    }

    perbaruiLabelInputRentang();
    updateHighlightRentang();
}

function resetRentangTanggal() {
    var inputMulai = document.getElementById("tgl_mulai");
    var inputSelesai = document.getElementById("tgl_selesai");
    if (inputMulai) inputMulai.value = "";
    if (inputSelesai) inputSelesai.value = "";
    sedangDragTanggal = false;
    sedangPilihTanggalKedua = false;
    titikAwalYMD = "";
    perbaruiLabelInputRentang();
    updateHighlightRentang();
}

function renderKalenderRentang() {
    var grid = document.getElementById("drDaysGrid");
    var selectBulan = document.getElementById("drMonthSelect");
    var inputTahun = document.getElementById("drYearInput");
    if (!grid) return;

    if (selectBulan) selectBulan.value = bulanTampil;
    if (inputTahun && document.activeElement !== inputTahun) {
        inputTahun.value = tahunTampil;
    }

    var hariIniYMD = formatYMD(sekarang.getFullYear(), sekarang.getMonth(), sekarang.getDate());
    grid.innerHTML = "";

    var hariPertamaJS = new Date(tahunTampil, bulanTampil, 1).getDay();
    var offsetSenin = (hariPertamaJS + 6) % 7;

    var jumlahHariBulanIni = new Date(tahunTampil, bulanTampil + 1, 0).getDate();
    var jumlahHariBulanLalu = new Date(tahunTampil, bulanTampil, 0).getDate();

    // 1. Tanggal sisa bulan sebelumnya
    for (var p = offsetSenin - 1; p >= 0; p--) {
        var elPrev = document.createElement("span");
        elPrev.className = "dr-day dr-day-muted";
        elPrev.textContent = jumlahHariBulanLalu - p;
        grid.appendChild(elPrev);
    }

    // 2. Tanggal bulan ini
    for (var d = 1; d <= jumlahHariBulanIni; d++) {
        (function(hariAngka) {
            var ymd = formatYMD(tahunTampil, bulanTampil, hariAngka);
            var elDay = document.createElement("button");
            elDay.type = "button";
            elDay.className = "dr-day";
            elDay.setAttribute("data-ymd", ymd);
            elDay.textContent = hariAngka;

            if (ymd === hariIniYMD) {
                elDay.classList.add("dr-day-today");
            }

            elDay.addEventListener("mousedown", function(e) {
                e.preventDefault();
                mulaiPilihAtauDrag(ymd);
            });

            elDay.addEventListener("mouseenter", function() {
                geserDiAtasTanggal(ymd);
            });

            grid.appendChild(elDay);
        })(d);
    }

    // 3. Tanggal awal bulan berikutnya
    var totalSel = offsetSenin + jumlahHariBulanIni;
    var sisaSel = (7 - (totalSel % 7)) % 7;
    for (var n = 1; n <= sisaSel; n++) {
        var elNext = document.createElement("span");
        elNext.className = "dr-day dr-day-muted";
        elNext.textContent = n;
        grid.appendChild(elNext);
    }

    updateHighlightRentang();
}

// Saat tombol mouse dilepas setelah melakukan drag rentang tanggal
window.addEventListener("mouseup", function() {
    if (sedangDragTanggal) {
        sedangDragTanggal = false;
        var inputMulai = document.getElementById("tgl_mulai");
        var inputSelesai = document.getElementById("tgl_selesai");
        // Jika user sudah nge-drag dari tanggal A ke tanggal B yang berbeda, langsung kunci rentangnya & tutup kalender
        if (inputMulai && inputSelesai && inputMulai.value !== inputSelesai.value) {
            sedangPilihTanggalKedua = false;
            perbaruiLabelInputRentang();
            var popup = document.getElementById("dateRangePopup");
            if (popup) {
                popup.classList.remove("show");
            }
        }
    }
});

// Inisialisasi label saat halaman dimuat
window.addEventListener("DOMContentLoaded", function() {
    var inputMulai = document.getElementById("tgl_mulai");
    if (inputMulai && inputMulai.value) {
        var parts = inputMulai.value.split("-");
        if (parts.length === 3) {
            tahunTampil = parseInt(parts[0], 10);
            bulanTampil = parseInt(parts[1], 10) - 1;
        }
    }
    perbaruiLabelInputRentang();
});

// Menutup modal dan popup kalender jika user klik di luar area
window.addEventListener("click", function(event) {
    var modal = document.getElementById("modalTambahCatatan");
    if (modal && event.target === modal) {
        modal.classList.remove("show");
    }

    var modalKat = document.getElementById("modalTambahKategori");
    if (modalKat && event.target === modalKat) {
        modalKat.classList.remove("show");
    }

    var wrapper = document.getElementById("dateRangeWrapper");
    var popup = document.getElementById("dateRangePopup");
    if (wrapper && popup && !wrapper.contains(event.target)) {
        popup.classList.remove("show");
        sedangDragTanggal = false;
        sedangPilihTanggalKedua = false;
    }
});
