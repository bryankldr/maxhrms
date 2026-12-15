# **Timesheet**

**Timesheets** mencatat siapa menghabiskan berapa waktu pada tanggal berapa, terhadap proyek dan biasanya salah satu tugasnya.

**Project → Timesheet** mencatat **siapa** menghabiskan **berapa waktu** (`HH:MM`) pada **tanggal berapa**, terhadap proyek dan, biasanya, salah satu tugasnya. Halaman memiliki hingga dua tab, masing-masing dengan lencana hitungan:

- **My Timesheets**: entri Anda sendiri. Terlihat oleh semua orang yang dapat membuka menu Timesheet.
- **All Timesheets**: ditampilkan kepada pengguna dengan `project.view_timesheet`, dan kepada siapa pun yang mengelola proyek atau tugas, atau menjadi anggota tugas. Dengan `project.view_timesheet` Anda melihat setiap entri. Tanpa itu Anda melihat entri Anda sendiri, entri pada tugas yang Anda kelola, dan entri pada proyek yang Anda kelola.

Setiap tab memiliki kotak pencarian (karyawan, proyek, dan tugas pada All Timesheets; proyek dan tugas pada My Timesheets), **Filter**, **Actions**, dan **Create**. Entri ditampilkan sebagai **list**, sebagai **cards** (masing-masing dengan karyawan, tanggal, proyek, tugas, dan waktu yang dihabiskan, strip berwarna untuk statusnya, dan menu dengan **Edit** dan **Delete**), atau sebagai **graph** (lihat di bawah), dan daftar memiliki dua tombol status (**In progress** dan **Completed**) serta dropdown **Quick filter** untuk tanggal. **Filter** membuka panel **Filter Timesheets** dari kanan, dengan kotak "Find a filter", kolom **Project**, **Task**, **Employee**, **Status**, dan **Date** di bawah *Timesheet*, **Start Date From** dan **End Date Till** di bawah *Advanced*, dan bagian *Group By*, dengan **Clear all** dan **Apply** di bawah. **Group by** menawarkan karyawan, proyek, tanggal, status, manajer pelapor, departemen, jabatan, jenis karyawan, dan perusahaan. Kolom daftar adalah Employee, Project, Task, Date, Hours Spent, Status, dan Description. **Actions** berisi **Delete** massal.

![Timesheet dalam tampilan kartu](media/timesheets-cards.png)

*Timesheet sebagai kartu, dengan tab My Timesheets dan All Timesheets di atas.*

![Panel Filter Timesheets](media/timesheets-filter.png)

*Panel Filter Timesheets.*

## **Mencatat waktu**

Formulir **Create Timesheet** meminta **Project**, **Task**, **Employee**, **Date** (hari ini secara bawaan), **Hours Spent** (`00:00` secara bawaan, dalam `HH:MM`), **Status** (In Progress secara bawaan), dan **Description**, dengan tombol **Save** dan **Save And Add Another**. Semua kecuali Description ditandai wajib, dan Description juga wajib saat menyimpan (lihat di bawah).

![Formulir Create Timesheet](media/timesheet-create.png)

*Mencatat waktu.*

- **Status hanya In Progress atau Completed.** Tidak ada langkah persetujuan, dan tidak ada yang menandatangani entri. Status adalah apa pun yang ditetapkan orang yang mencatat waktu.
- Pemilih mempersempit seiring Anda memilih. Daftar **Project** memuat proyek yang Anda kelola atau menjadi anggotanya melalui tugas, atau setiap proyek jika Anda memiliki `project.add_timesheet`. Memilih proyek memuat tugas-tugasnya yang dapat Anda catat. Memilih tugas memuat siapa yang dapat menjadi entri: project manager dapat mencatat untuk dirinya sendiri, manajer tugasnya, dan anggotanya, task manager untuk dirinya sendiri dan anggota tugas, dan orang lain hanya untuk dirinya sendiri.
- **Kelayakan diperiksa lagi saat menyimpan.** Mencatat terhadap tugas memerlukan karyawan menjadi manajer atau anggota tugas itu, atau manajer proyeknya. Mencatat terhadap proyek tanpa tugas memerlukan karyawan mengelola proyek, atau mengelola atau menjadi anggota salah satu tugasnya.
- **Description wajib**, meski formulir tidak menandainya dengan bintang. Entri dengan deskripsi kosong ditolak.
- **Tanggal di masa depan ditolak.**
- Manajer proyek juga dapat membuat tugas baru dari formulir ini.

## **Mengedit dan menghapus**

- Anda dapat mengedit entri jika memiliki `project.change_timesheet`, entri itu milik Anda, atau karyawannya melapor kepada Anda. **Edit** membuka formulir **Update Timesheet** dengan kolom yang sama, terisi, dan hanya tombol **Save**.
- Anda dapat menghapus entri jika memiliki `project.delete_timesheet`, entri itu milik Anda, atau Anda mengelola tugas atau proyeknya.
- Tombol edit dan delete baris diaktifkan untuk entri milik karyawan sendiri, untuk manajer tugas dan proyek, dan untuk pemegang `project.change_timesheet` atau `project.delete_timesheet`, dan teredup jika tidak. Manajer pelapor yang bukan salah satu dari ini diizinkan mengedit, tetapi tombol baris tampil teredup.
- Mengklik entri membuka pop-up **Details**. Headernya menampilkan karyawan (dengan tautan ke profilnya) dan proyek, lalu tugas, tanggal, jam, status, dan deskripsi. Pop-up memiliki panah sebelumnya dan berikutnya, serta tombol **Edit**, **Delete**, dan, untuk pengguna dengan `project.view_timesheet`, **View Timesheet Chart**.

![Pop-up detail entri timesheet](media/timesheet-details.png)

*Detail sebuah entri.*

## **Grafik**

Ikon **graph** di bilah alat membuka pop-up berjudul "Personal Timesheet of" dan nama Anda: grafik batang jam Anda yang dicatat per proyek per hari, dengan dropdown **Week** / **Month** dan tombol **Previous** dan **Next**. Legenda menamai setiap proyek dengan warna. Tombol **View Timesheet Chart** pada entri membuka grafik yang sama untuk karyawan entri tersebut.

![Grafik timesheet pribadi](media/timesheet-graph.png)

*Grafik timesheet pribadi.*

**Ini adalah catatan pelacakan proyek yang berdiri sendiri.** Jam yang dicatat di sini tidak memberi makan Payroll atau Attendance dengan cara apa pun. Jika Anda mengharapkan jam proyek yang dicatat menjadi jam yang dapat ditagih atau dibayar di tempat lain, koneksi itu tidak ada dalam versi ini.
