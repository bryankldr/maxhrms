# **Dasbor Utama**

Bagian atas dasbor analitik: header, daftar periksa pengaturan, tombol periode, dan empat kartu KPI.

## **Sekilas tentang halaman**

![Dasbor utama untuk administrator dengan header dan kartu KPI](media/dashboard-overview.png)

1. Nama perusahaan
2. Indikator penyegaran dan saklar auto-refresh
3. Tombol periode dan rentang tanggal
4. Dasbor Saya
5. Kustomisasi
6. Empat kartu KPI

*Daftar periksa pengaturan akan berada di antara tombol dan kartu; tidak ditampilkan di sini karena ruang kerja ini sudah menyelesaikan pengaturannya.*

Dari atas ke bawah:

- **Perusahaan** menunjukkan perusahaan mana yang menjadi cakupan angkanya. Tulisan **Semua perusahaan** muncul bila Anda belum memilih satu. Ubah dengan pemindah perusahaan di bilah atas.
- **Baru saja** di bawah nama perusahaan memberi tahu seberapa segar angkanya (berubah menjadi "5m lalu" dan seterusnya). Panah kecil di sebelahnya adalah saklar on/off untuk **auto-refresh**. Selama aktif (bawaan), kartu dan grafik dimuat ulang sendiri setiap lima menit tanpa memuat ulang halaman. Klik untuk menjeda auto-refresh; ikon berubah menjadi tanda jeda. Pilihan diingat oleh peramban Anda. Auto-refresh menunggu selama tab disembunyikan (dibaca dari kode produk).
- **Tombol periode** dan dua kotak tanggal mengatur rentang tanggal grafik.
- **Dasbor Saya** dan **Kustomisasi** adalah tombol di sebelah kanan.
- Di bawahnya muncul daftar periksa pengaturan (hanya bila relevan), empat kartu KPI, grafik, dan di sebelah kanan, panel samping.
- Urutan grafik mengikuti yang disimpan masing-masing orang di Kustomisasi, sehingga dua orang dapat melihat grafik yang sama dalam urutan berbeda. Pada workspace demo, halaman administrator menempatkan Gender Distribution di samping Department Headcount, sedangkan halaman pengguna HR menempatkan Leave Trends di sana. Tangkapan layar grafik tersebut diambil dari halaman mana pun yang menampilkannya berdampingan.

Setiap kartu dan grafik dimuat sendiri-sendiri, sehingga Anda mungkin melihat momen pemuatan singkat saat halaman dibuka.

## **Daftar periksa pengaturan**

Pada instalasi baru, banner merah berjudul **Get started with MAX HRMS** muncul di atas kartu.

![Banner daftar periksa pengaturan dengan delapan langkah dan kartu Langkah berikutnya](media/dashboard-setup-checklist.png)

1. Judul
2. Tombol tutup
3. Delapan lingkaran langkah
4. Kartu Langkah berikutnya
5. Siapkan sekarang

*Gambar ini diambil pada instalasi uji yang baru. Workspace demo tidak menampilkan banner (lihat di bawah).*

Delapan langkahnya adalah First Employee, Company, Departments, Job Positions, Shift, Shift Schedule, Work Type, dan Mail Server. Lingkaran yang dicentang berarti langkah itu selesai. Kartu di bawahnya menyebut langkah berikutnya dan memiliki tombol **Set up now** yang membuka halaman yang tepat.

Hal-hal yang perlu diketahui:

- **Workspace demo tidak menampilkannya.** Kami masuk sebagai kedua administrator dan sebagai pengguna lain di sana dan banner tidak muncul di halaman untuk semua mereka. Baik semua langkah pengaturan sudah selesai atau banner sudah disembunyikan, sehingga kami tidak dapat mengambil tangkapan layar baru dan mempertahankan yang dari instalasi uji yang baru.
- Hanya administrator yang melihatnya. Artinya superuser, staf, dan siapa pun yang diizinkan menambah departemen atau perusahaan.
- Banner hilang dengan sendirinya ketika kedelapan langkah selesai.
- Tanda silang di kanan atas menyembunyikannya hanya untuk Anda, untuk perusahaan tempat Anda berada. Tidak menyembunyikannya untuk administrator lain (dibaca dari kode produk).

## **Tombol periode**

Di kanan atas Anda dapat memilih **Today**, **This Week**, **Last Week**, **This Month**, **Last Month**, atau **This Year**. Anda juga dapat mengetik tanggal sendiri di dua kotak tanggal. Halaman terbuka pada **This Month**.

![Last Week terpilih dengan kotak tanggal menampilkan 11/23/2026 hingga 11/29/2026](media/dashboard-period-last-week.png)

1. Tombol Last Week
2. Tanggal Dari
3. Tanggal Sampai

Periode tidak mengubah segalanya. Ini adalah bagian yang sering mengejutkan orang:

| Berubah mengikuti periode | Tidak berubah |
|---|---|
| Leave Trends | Empat kartu KPI (selalu hari ini) |
| Leave Type Breakdown | Department Headcount dan Gender Distribution (selalu saat ini) |
| Hire vs Turnover (enam bulan berakhir di hari terakhir periode) | Attendance Daily Overview (selalu hari ini) |
| Open Tickets by Priority dan Overdue Tickets | Recruitment Pipeline Trend (selalu kandidat saat ini) |
| | Pending Approvals (selalu semua tanggal) |

![Leave Trends menampilkan 23 hingga 29 November sementara Department Headcount tetap sama](media/dashboard-period-last-week-charts.png)

1. Leave Trends
2. Department Headcount

*Leave Trends kini mencakup 23 hingga 29 November. Department Headcount tidak berubah karena selalu menampilkan hari ini.*

Catatan rilis juga menyebut pengaturan untuk hari pertama minggu, yang mengubah cakupan tombol minggu. Kami tidak mengujinya.

## **Kartu KPI**

Empat kartu di atas adalah angka langsung untuk hari ini. Setiap kartu adalah tautan: klik untuk membuka daftar yang sesuai, sudah difilter.

![Empat kartu KPI](media/dashboard-kpi-cards.png)

1. Total Employees
2. Checked In Today
3. Not Checked In Today
4. On Leave

*Tidak satu pun lencana yang dijelaskan di bawah yang muncul di workspace demo hari ini.*

- **Total Employees** menghitung karyawan aktif. Lencana hijau **+N This Month** muncul saat ada orang bergabung bulan ini. Membukanya membuka daftar karyawan.
- **Checked In Today** menghitung orang yang memiliki catatan kehadiran untuk hari ini. Seseorang dengan cuti setengah hari yang disetujui dihitung sebagai sedang cuti, bukan sudah absen masuk. Membukanya membuka karyawan yang sudah absen hari ini.
- **Not Checked In Today** menghitung orang yang diharapkan hadir tetapi belum absen dan tidak sedang cuti. Lencana merah **No Shift Assigned** menunjukkan berapa banyak karyawan yang tidak memiliki shift; orang tanpa shift tidak diharapkan hadir kecuali mereka tetap absen. Pada hari libur mingguan atau hari libur nasional, kartu ini menampilkan 0 dan kartu Checked In menampilkan lencana **on week off** sebagai gantinya (dibaca dari kode produk).

  > **Setelah 2.4.0: per orang, bukan per perusahaan** (dibaca dari sumber 2 Desember 2026; belum dijalankan). Pada 2.4.0 aturan "week off" bersifat menyeluruh: jika hari ini adalah hari libur atau hari libur mingguan bagi perusahaan, tidak ada yang diharapkan hadir. Kini setiap orang diperiksa terhadap roster. Siapa pun yang roster-nya libur hari ini (week off, hari libur yang berlaku bagi mereka, hari libur mingguan, atau hari libur yang ditetapkan planner secara manual) tidak diharapkan hadir, kecuali mereka tetap absen. Mereka tidak dimasukkan ke **Not Checked In Today**, dan lencana **on week off** pada kartu Checked In menghitung mereka. Jadi pada Sabtu biasa, staf yang bekerja pada Sabtu tetap dihitung sebagai diharapkan sementara yang lain dihitung sebagai week off. Lihat [bab Karyawan](/hr-id/functional/v2/employee), bagian *Setelah 2.4.0: roster menentukan siapa bekerja kapan*.
- **On Leave** menghitung karyawan berbeda yang memiliki cuti disetujui hari ini. Cuti setengah hari menambahkan lencana amber **Half Day**. Membukanya membuka permintaan cuti yang disetujui untuk hari ini.

Lencana bergantung pada data. Pada workspace demo tidak ada yang muncul, yang sesuai dengan datanya (tidak ada karyawan baru bulan ini, tidak ada yang tanpa shift, tidak ada cuti setengah hari, dan hari ini adalah hari kerja biasa), sehingga kartu hanya menampilkan angka. Deskripsi lencana berasal dari salinan uji sebelumnya dan kode produk.

Kartu mengikuti izin Anda. Tiga kartu pertama memerlukan izin *view employee* dan yang terakhir memerlukan *view leave request*. Tanpa izin tersebut kartu tetap menampilkan angkanya tetapi bukan tautan.

**Tim atau perusahaan?** Bila Anda tidak memiliki izin *view employee*, kartu hanya menghitung orang yang melapor kepada Anda. Pada workspace demo seorang manajer melihat 18 karyawan di mana administrator melihat 35. Lihat [Apa yang dilihat manajer dan pengguna HR](/hr-id/functional/v2/dashboard/manager-hr-view) untuk grafiknya, yang berperilaku berbeda.
