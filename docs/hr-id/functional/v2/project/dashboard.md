# **Dasbor Proyek**

**Project Dashboard** menunjukkan apa yang perlu perhatian sekarang, plus grafik untuk status tugas, proyek aktif, jam timesheet, dan kontributor.

**Project → Dashboard** terlihat oleh siapa pun yang memiliki `project.view_project`, manajer pelapor, manajer proyek, atau manajer tugas. Judul menampilkan tanggal hari ini, dengan indikator refresh di bawahnya ("Just now", lalu "1m ago", dan seterusnya). Di kanan atas ada tombol periode (**Today**, **This Week**, **Last Week**, **This Month**, **Last Month**, **This Year**), pemilih tanggal Dari / Sampai, dan tombol **Customize**. **Customize** membuka panel tempat Anda memilih kartu grafik mana yang ditampilkan dan dalam urutan apa, dan pilihan disimpan hanya di browser Anda. Halaman dibuka pada bulan berjalan.

![Dasbor Proyek dengan empat kartu, grafik, dan panel](media/project-dashboard.png)

*Dasbor Proyek.*

## **Kartu KPI**

Empat kartu ini selalu diukur dari hari ini. Pemilih periode tidak mengubahnya, sehingga selalu menjawab "apa yang perlu perhatian sekarang". Setiap kartu membuka daftar Tasks atau Projects yang sesuai saat diklik.

- **Today's Tasks**: tugas terbuka (To Do atau In Progress) yang tanggal akhirnya hari ini.
- **Nearing Deadline**: tugas terbuka yang berakhir dalam 14 hari ke depan.
- **Overdue Tasks**: tugas terbuka yang tanggal akhirnya sudah lewat.
- **Projects Ending Soon**: proyek In Progress yang berakhir dalam 14 hari ke depan.

Tugas yang sudah ditandai **Expired** dikecualikan dari ketiga kartu tugas, sehingga angka pada kartu selalu cocok dengan daftar yang dibukanya.

## **Grafik dan panel**

Subjudul setiap kartu mengulang periode, misalnya "This Month · November 2026", dan grafik kosong menyebutkan apa yang hilang ("No in-progress projects in this period").

- **Task Status**: donat tugas aktif menurut status (To Do, In Progress, Completed, Expired), dengan total di tengah. Completed dan Expired dimulai nonaktif di legenda, sehingga grafik dibuka pada yang masih perlu dikerjakan. Mengklik irisan membuka daftar Tasks untuk status tersebut.
- **Top Active Projects**: proyek In Progress diperingkat menurut jumlah tugas yang mereka miliki (delapan teratas), dengan tanggal akhir tiap proyek. Mengklik satu membuka daftar tugas proyek tersebut.
- **Project Timesheet**: jam yang dicatat per proyek, sebagai batang bertumpuk. Rentang hingga sekitar dua bulan menampilkan satu batang per hari, dan rentang lebih panjang menampilkan satu per bulan. Hanya enam proyek dengan jam terbanyak yang mendapat warna sendiri, sisanya digabung ke **Other**.
- **Top Contributors**: karyawan diperingkat menurut jumlah tugas yang menjadi anggota mereka yang Completed dan memiliki tanggal akhir dalam periode terpilih. Menampilkan sepuluh teratas, dengan lencana hitungan untuk totalnya.
- **Task Deadlines**: tugas yang jatuh tempo dalam 14 hari ke depan, dan tugas yang sudah lewat tenggat, yang tidak Completed. Memiliki lencana hitungan, dan setiap baris menampilkan tugas, proyek, dan tanggal akhirnya, serta tag **Overdue** jika berlaku. Berbeda dengan kartu **Overdue Tasks**, panel ini juga mencantumkan tugas yang sudah ditandai Expired, sehingga hitungannya dapat lebih tinggi dari kartu tersebut.

Hal yang perlu diketahui:

- **Task Status** dan **Top Active Projects** menyertakan tugas atau proyek ketika rentang tanggal mulai-sampai-akhirnya tumpang tindih dengan periode terpilih. Tanggal akhir yang kosong dihitung masih terbuka, dan tanggal mulai yang kosong dihitung sudah dimulai.
- **Project Timesheet** dan **Top Contributors** menggunakan tanggal catatan yang dicatat dan tanggal akhir tugas, masing-masing. Keduanya tidak bergantung pada aturan tumpang tindih.
- Tugas dan proyek yang diarsipkan dikecualikan.
- **Dasbor tidak dipersempit ke pekerjaan Anda sendiri.** Semua orang yang dapat melihat datanya melihat angka tingkat perusahaan, bukan hanya proyek yang menjadi anggota mereka.
- Menjadi manajer pelapor cukup untuk membuka halaman, tetapi panel datanya memerlukan `project.view_project` atau peran manajer proyek, manajer tugas, atau anggota tugas. Manajer pelapor tanpa salah satunya melihat halaman tanpa data.
