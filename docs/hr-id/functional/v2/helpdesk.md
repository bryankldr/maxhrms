# **Tiket (Helpdesk)**

Modul Tickets (disebut Helpdesk pada versi lama) menjalankan sistem tiketting internal. Karyawan mengajukan tiket, tiket diteruskan ke departemen, jabatan, atau orang tertentu, dan diselesaikan dengan komentar dan lampiran sepanjang proses. Ditemukan di sidebar di bawah **Tickets**, dengan tiga submenu: **Dashboard**, **Tickets**, dan **Configuration**.

Berbeda dengan kebanyakan modul lain, **Tickets tidak memiliki gerbang izin pada entri sidebar itu sendiri**. Setiap karyawan yang masuk dapat membukanya, dan apa yang dilihat setiap orang setelah masuk dibatasi oleh kepemilikan, penugasan, dan manajemen. Entri **Dashboard** dan **Configuration** digerbang oleh izin.

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0. Tangkapan layar berasal dari workspace demo untuk perusahaan demo "Lakeside Works Inc.". Layar administrator direkam dengan masuk sebagai administrator HR. **My Tickets** direkam dengan masuk sebagai karyawan biasa yang memiliki dua tiket, karena administrator tidak memiliki satu pun. Dashboard direkam dengan periode **This Year**, sehingga Resolution Rate dan garis Ticket Trend memiliki data. Semua diperiksa terhadap kode produk 2.4.0. Dashboard dan daftar, formulir Create Ticket, halaman tiket, tampilan kanban, dan tab Department Managers juga diperiksa di layar. Tombol aksi baris, dan apa yang terjadi saat Anda membuat, mengambil, mengarsipkan, atau menghapus tiket, dibaca dari kode produk dan tidak dijalankan.
:::

## **Apa yang baru di 2.4.0**

Jika Anda menggunakan versi lama, berikut perubahan yang akan Anda perhatikan lebih dulu. Di sidebar modul kini disebut **Tickets**.

- **Dashboard yang dibangun ulang.** Ia memiliki empat kartu (**Open Tickets**, **Resolution Rate**, **Overdue**, **Unassigned**), tombol periode, pemilih tanggal, refresh otomatis, **Customize**, dan panel **Recent Tickets**. Kartu Avg Resolution, SLA Compliance, Assignee Workload, dan panel Overdue Tickets yang lama dihapus. Lihat [Helpdesk Dashboard](/hr-id/functional/v2/helpdesk/dashboard).
- **Tab Suggested Tickets** dengan tiket yang belum diambil dan diteruskan ke departemen atau jabatan Anda. Mengambil tiket langsung menugaskannya, tanpa langkah persetujuan.
- **Tampilan kanban, tombol status, filter, pengelompokan, dan aksi massal**, termasuk arsip dan batal arsip. Daftar terbuka dengan filter **Is open: True**, sehingga tiket Resolved dan Canceled tersembunyi sampai Anda memintanya.
- **Routing.** Tiket diteruskan ke departemen atau jabatan dengan **Assigning Type** dan **Forward To**, dan pemilik, penanggung jawab, serta manajer departemen diberi tahu.
- **Halaman tiket baru** dengan hitungan mundur tenggat, status yang dapat diedit, prioritas, tag, dan satu linimasa aktivitas untuk komentar dan perubahan.
- **Tab Ticket Tags** di Configuration, dan aturan bahwa manajer departemen harus berasal dari departemen tersebut.
- **Tidak ada SLA.** Tenggat adalah tanggal biasa yang Anda atur sendiri. Tidak ada yang diturunkan dari prioritas atau tipe, dan tidak ada yang eskalasi ketika tenggat terlewat.
- **FAQ tidak lagi bagian dari modul ini.** Ia dipindahkan ke modul Employee.

## **Bagaimana modul ini tersusun**

Entri sidebar adalah **Tickets**, dengan tiga submenu.

1. **Jenis tiket** (misalnya *IT Service Desk* atau *Benefits and Payroll*) didefinisikan di [Configuration](/hr-id/functional/v2/helpdesk/configuration), masing-masing dengan prefiks ID seperti *ITS* atau *BEN*.
2. Sebuah [tiket](/hr-id/functional/v2/helpdesk/tickets) memiliki pemilik, tipe, prioritas, tenggat, dan status, serta diteruskan ke departemen atau jabatan.
3. Tiket bergerak melalui status **New, In Progress, On Hold, Resolved**, dan **Canceled**, dalam urutan apa pun.
4. [Dashboard](/hr-id/functional/v2/helpdesk/dashboard) melaporkan tiket terbuka, terlambat, dan belum ditugaskan, serta tingkat penyelesaian.

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [Helpdesk Dashboard](/hr-id/functional/v2/helpdesk/dashboard) | **Tickets → Dashboard** | Volume tiket, tingkat penyelesaian, tiket terlambat dan belum ditugaskan |
| [Tickets](/hr-id/functional/v2/helpdesk/tickets) | **Tickets → Tickets** | Membuat, merutekan, mengambil, dan mengerjakan tiket |
| [Helpdesk Configuration](/hr-id/functional/v2/helpdesk/configuration) | **Tickets → Configuration** | Manajer departemen, tipe tiket, dan tag |

## **Siapa dapat melakukan apa**

- **Melihat Tickets sama sekali**: tanpa gerbang, setiap karyawan dapat masuk.
- **Membuka satu tiket**: pemilik atau pembuatnya, penanggung jawab, manajer atasan pemilik, atau pemegang izin terkait.
- **Melihat tab All Tickets**: menjadi manajer atasan, atau memegang `helpdesk.view_ticket`.
- **Dashboard**: `helpdesk.view_ticket`.
- **Mengubah status tiket**: pemiliknya, siapa pun yang ditugaskan padanya, manajer departemen/jabatan terkait, atau `helpdesk.change_ticket`.
- **Menugaskan ulang tiket** (Change Assignees): lebih sempit, hanya pemegang `helpdesk.change_ticket` atau manajer departemen/jabatan.
- **Arsip dan batal arsip massal**: `helpdesk.change_ticket`.
- **Menghapus tiket**: `helpdesk.delete_ticket`, plus (hanya untuk aksi tiket tunggal) pembatasan status-harus-New di atas.
- **Configuration** (ketiga tabnya): salah satu dari `helpdesk.view_departmentmanager`, `helpdesk.view_tickettype`, atau `base.view_tags`, dengan izin `add_*` / `change_*` / `delete_*` untuk mengedit.

Izin diberikan pada pengaturan Roles / Permissions, di mana aplikasi ini tercantum sebagai **Ticket**.
