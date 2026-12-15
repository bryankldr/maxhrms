# **Proyek**

Modul Project melacak proyek, tugas di bawahnya, dan jam yang dicatat orang terhadap pekerjaan itu. Ditemukan di sidebar di bawah **Project**, dengan empat submenu: **Dashboard**, **Projects**, **Tasks**, dan **Timesheet**.

Aksesnya lebih luas daripada pemeriksaan satu izin. Menu **Project** muncul untuk siapa pun yang memegang izin `project.*`, **atau** mengelola proyek mana pun, **atau** mengelola tugas mana pun, **atau** menjadi anggota tugas mana pun. Setiap submenu kemudian menambahkan kondisinya sendiri (lihat Izin, secara singkat), sehingga seseorang yang hanya menjadi anggota tugas melihat Projects, Tasks, dan Timesheet tetapi bukan Dashboard.

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0. Tangkapan layar berasal dari perusahaan demo, "Lakeside Works Inc.", masuk sebagai administrator HR. Semua diperiksa terhadap kode produk 2.4.0, dan setiap layar Project juga telah dilihat pada demo yang berjalan, termasuk pop-up Import Project, konfirmasi arsip massal, dan panel filter untuk Projects, Tasks, dan Timesheets. Apa yang dilakukan sebuah aksi saat Anda mengkliknya, seperti membuat, menghapus, mengimpor, atau mengarsipkan, dideskripsikan dari kode produk.
:::

## **Apa yang baru di 2.4.0**

Jika Anda menggunakan versi lama, berikut perubahan yang akan Anda perhatikan lebih dulu.

- **Dashboard baru.** Kartu proyek Total / Active / Completed / Overdue yang lama, Project Pipeline, dan Project Activity Trend dihapus. Kini ada empat kartu tugas-dan-tenggat (**Today's Tasks**, **Nearing Deadline**, **Overdue Tasks**, **Projects Ending Soon**) dan grafik **Project Timesheet**. **Top Contributors** dan **Task Deadlines** tetap ada. Lihat [Project Dashboard](/hr-id/functional/v2/project/dashboard).
- **Arsip dan batal arsip** untuk proyek dan tugas, dengan filter terarsip.
- **Impor dan ekspor proyek**, dengan template impor dan berkas error.
- **Tab Projects** pada profil karyawan, field **Company** pada proyek, dan **tampilan kartu** dengan lencana jumlah tugas.
- **Papan tugas yang lebih kaya.** Header proyek dengan dropdown Status, dropdown Status per kartu, tampilan daftar, tugas quick-add, dan formulir **Create Project Stage** dengan sakelar **End Stage**. Lihat [Projects](/hr-id/functional/v2/project/projects).
- **Halaman Tasks yang lebih kaya.** Jam teralokasi, bilah **Timesheet Progress**, chip tenggat, filter Quick, pengelompokan, dan manajer atasan kini melihat tugas bawahan mereka. Lihat [Tasks](/hr-id/functional/v2/project/tasks).
- **Timesheet** memiliki tab **My Timesheets** dan **All Timesheets**, tampilan kartu, panel **Filter Timesheets**, hapus massal, dan pop-up grafik pribadi dengan Week / Month. Project kini ditandai wajib dalam formulir. Lihat [Timesheets](/hr-id/functional/v2/project/timesheets).

## **Bagaimana modul ini tersusun**

1. **Proyek** memiliki manajer, tanggal, status, dan berkas proyek.
2. Setiap proyek memiliki **tahap (stage)** (proyek baru mendapat satu, berjudul *Todo*) yang membentuk papan tugasnya.
3. **Tugas** berada dalam tahap, dimiliki proyek, dan memiliki manajer, anggota, tanggal, dan jam teralokasi. Tugas juga memiliki **Status** yang terpisah dari tahapnya.
4. **Timesheet** mencatat jam yang dihabiskan karyawan pada tugas atau proyek.
5. Jam yang dicatat adalah catatan proyek yang mandiri. Mereka tidak masuk ke Payroll atau Attendance.

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [Project Dashboard](/hr-id/functional/v2/project/dashboard) | **Project → Dashboard** | Tugas hari ini, tenggat, jam proyek, dan kontributor teratas |
| [Projects](/hr-id/functional/v2/project/projects) | **Project → Projects** | Daftar proyek, dan papan tugas setiap proyek |
| [Tasks](/hr-id/functional/v2/project/tasks) | **Project → Tasks** | Setiap tugas di semua proyek |
| [Timesheets](/hr-id/functional/v2/project/timesheets) | **Project → Timesheet** | Jam yang dicatat terhadap proyek dan tugas |

## **Siapa dapat melakukan apa**

- **Melihat menu Project**: izin `project.*` apa pun, atau mengelola proyek mana pun, mengelola tugas mana pun, atau menjadi anggota tugas mana pun.
- **Dashboard**: `project.view_project`, menjadi manajer atasan, manajer proyek, atau manajer tugas. Anggota tugas biasa tidak melihatnya.
- **Projects**: `project.view_project`, atau mengelola proyek, mengelola tugas, atau menjadi anggota tugas.
- **Tasks**: `project.view_task`, atau salah satu dari tiga peran yang sama.
- **Timesheet**: `project.view_timesheet`, atau salah satu dari tiga peran yang sama.
- **Membuat proyek**: `project.add_project`. **Membuat tugas**: mengelola proyek, atau `project.add_task`.
- **Mengedit proyek**: manajernya, siapa pun yang mengelola atau menjadi anggota salah satu tugasnya, atau `project.change_project`.
- **Menghapus atau mengarsipkan proyek, atau membuat atau menghapus tahap**: manajer proyek tersebut atau superuser. Memegang `project.delete_project` saja tidak cukup.
- **Mengedit tugas**: manajer tugasnya, manajer proyeknya, `project.change_task`, atau `project.change_project`. Anggota tugas juga dapat memindahkannya antar tahap dan status pada papan proyek.
- **Menghapus tugas**: manajer tugasnya, manajer proyeknya, atau superuser.
- **Melihat semuanya di Tasks**: `project.view_task`. Semua orang lain melihat tugas seperti dijelaskan di atas.
- **Mencatat waktu**: mengelola atau menjadi anggota proyek atau tugas, atau memegang `project.add_timesheet`, seperti dijelaskan di atas.
- **Mengedit atau menghapus entri timesheet orang lain**: `project.change_timesheet` atau `project.delete_timesheet`, manajer atasan karyawan (edit), atau manajer tugas/proyek (delete).
- **Menjadi manajer atasan** seseorang pada proyek tidak memberikan akses tambahan apa pun, kecuali ke **Dashboard**.

Izin diberikan pada pengaturan Roles / Permissions, di mana aplikasi ini tercantum sebagai **Project**.

## **Catatan tentang tangkapan layar**

- Tangkapan layar selebar 1440 piksel, kecuali Dashboard (1700) dan papan Tasks (1840), yang lebih lebar agar setiap panel dan kolom terlihat.
- Setelah dashboard dimuat pada periode tanpa entri timesheet, memilih **This Year** menggambar grafik tetapi meninggalkan pesan "No timesheet entries in this period" di atasnya. Memuat ulang menampilkan grafik saja. Tangkapan layar diambil setelah pemuatan ulang.
- Pada halaman Timesheet hanya tab yang terbuka menampilkan hitungannya, dan tab lain terbaca 0 sampai Anda beralih ke sana. Tangkapan layar tampilan kartu menunjukkan My Timesheets pada 0 karena alasan itu.
- Grafik timesheet pribadi terbuka pada minggu berjalan. Tangkapan layar mundur ke minggu yang memiliki batang.
