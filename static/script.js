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

// Fungsi untuk membuka Modal Form Tambah Catatan Keuangan
function bukaModalTambah() {
    var modal = document.getElementById('modalTambahCatatan');
    if (modal) {
        modal.classList.add('show');
    }
}

// Fungsi untuk menutup Modal Form Tambah Catatan Keuangan
function tutupModalTambah() {
    var modal = document.getElementById('modalTambahCatatan');
    if (modal) {
        modal.classList.remove('show');
    }
}

// Menutup modal jika user klik area gelap di luar kotak form
window.addEventListener('click', function(event) {
    var modal = document.getElementById('modalTambahCatatan');
    if (modal && event.target === modal) {
        modal.classList.remove('show');
    }
});
