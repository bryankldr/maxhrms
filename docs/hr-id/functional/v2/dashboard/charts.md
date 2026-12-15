# **Grafik**

Di bawah kartu, dasbor analitik menampilkan hingga sepuluh grafik. Halaman ini menjelaskan masing-masingnya.

Di bawah kartu, grafik tersusun dalam dua kolom. Setiap grafik memiliki judul dan baris singkat di bawahnya yang menyatakan apa yang dihitung dan untuk tanggal mana. Sebagian besar grafik dapat diklik: klik irisan atau batang dan MAX HRMS membuka daftar yang sesuai, sudah difilter. Klik memerlukan izin untuk daftar tersebut.

| Grafik | Menampilkan apa | Memerlukan |
|---|---|---|
| Department Headcount | Karyawan aktif per departemen | Tidak ada yang khusus |
| Leave Trends | Cuti disetujui dalam periode, per departemen | *View leave request* |
| Gender Distribution | Karyawan aktif menurut gender, keseluruhan atau per departemen | Tidak ada yang khusus |
| Leave Type Breakdown | Cuti disetujui dan tertunda per jenis cuti | *View leave request* |
| Attendance Daily Overview | Jumlah tepat waktu, terlambat, dan pulang awal hari ini per departemen | *View attendance*, atau menjadi manajer |
| Recruitment Pipeline Trend | Kandidat di setiap tahap, untuk setiap rekrutmen terbuka | *View recruitment* |
| Shortlisting Timeline | Kandidat yang masuk shortlisting selama setahun (nonaktif secara bawaan) | *View recruitment* |
| Hire vs Turnover | Karyawan baru dan keluar selama enam bulan | *View employee* |
| Open Tickets by Priority | Tiket helpdesk terbuka menurut prioritas dan status | *View ticket* |
| Overdue Tickets | Tiket melewati tenggat, paling terlambat lebih dulu | *View ticket* |

Grafik yang tidak diizinkan untuk Anda lihat tidak akan muncul di halaman.

## **Department Headcount dan Leave Trends**

![Donat Department Headcount dan grafik garis Leave Trends](media/dashboard-headcount-leave-trends.png)

1. Judul Department Headcount
2. Donat
3. Judul Leave Trends
4. Ikon dasbor Open Leave
5. Legenda departemen dengan chip +1 Departments

**Department Headcount** adalah donat. Angka di tengah adalah total. Di bawahnya, baris chip menyebut departemen (di sini Engineering, Sales, Design, People, dan Finance). Bila tidak muat, chip terakhir, seperti **+1 Departments** di bawah Leave Trends pada tangkapan layar, membuka daftar kecil dengan kotak centang untuk setiap departemen. Hapus centang departemen untuk mengeluarkannya dari grafik. Klik irisan untuk membuka daftar karyawan departemen tersebut.

**Leave Trends** adalah grafik garis permintaan cuti unik yang disetujui dalam periode, satu garis per departemen. Ikon panah kecil di kanan atas membuka dasbor Leave. Klik titik pada grafik untuk membuka permintaan cuti untuk rentang tanggal tersebut, dikelompokkan per departemen dan karyawan.

Arahkan kursor ke irisan atau titik mana pun untuk melihat angka pasti.

![Tooltip di atas batang yang menunjukkan angka total, disetujui, dan tertunda](media/dashboard-chart-tooltip.png)

1. Tooltip
2. Judul Leave Type Breakdown

*Tooltip berada di atas batang Annual Leave.*

## **Gender Distribution dan Leave Type Breakdown**

![Donat Gender Distribution dan batang Leave Type Breakdown](media/dashboard-gender-leave-breakdown.png)

1. Drop-down Overall
2. Legenda gender
3. Judul Leave Type Breakdown
4. Batang
5. Chip +6 Leave Types

**Gender Distribution** menampilkan Female, Male, Other, dan, bila berlaku, Not Specified (workspace demo hanya memiliki Female dan Male). Drop-down di kanan atas beralih antara **Overall** dan **Department-wise**.

![Gender Distribution sebagai batang bertumpuk per departemen](media/dashboard-gender-by-department.png)

1. Pilihan Department-wise
2. Satu batang bertumpuk per departemen

**Leave Type Breakdown** memiliki satu batang untuk setiap jenis cuti. Setiap batang dibagi menjadi **Approved** (hijau) dan **Pending** (amber). Permintaan dihitung untuk periode bila salah satu harinya jatuh di dalamnya, sehingga cuti yang dimulai tanggal 28 masih tampil di bulan baru. Klik batang untuk membuka permintaan cuti untuk jenis dan status tersebut.

## **Attendance Daily Overview**

![Batang Attendance Daily Overview untuk setiap departemen](media/dashboard-attendance-overview.png)

1. Judul kartu
2. Pesan status kosong

*Belum ada yang absen pada hari tangkapan layar, sehingga tidak ada batang dan tidak ada legenda departemen.*

Grafik ini selalu menampilkan **hari ini**, apa pun periode yang Anda pilih. Ada satu batang per departemen, dibagi menjadi **On Time**, **Late Arrival**, dan **Early Departure**. Gunakan chip legenda untuk menyertakan atau mengeluarkan departemen. Bila belum ada yang absen, kartu menampilkan "No attendance records available", seperti pada tangkapan layar. Pada hari dengan kehadiran Anda melihat batangnya, dan pada salinan uji sebelumnya setiap karyawan yang sudah absen tepat waktu, sehingga batangnya semua hijau.

## **Recruitment Pipeline Trend**

![Recruitment Pipeline Trend dengan satu batang per tahap dan satu warna per rekrutmen](media/dashboard-recruitment-pipeline.png)

1. Judul kartu
2. Batang tahap
3. Tiga rekrutmen pada legenda

Baris di bawah judul menyatakan apa yang dihitung: semua rekrutmen terbuka (tiga di workspace demo), dengan jumlah kandidat aktif di setiap tahap. Pemilih tanggal tidak memengaruhinya. Setiap rekrutmen memiliki warnanya sendiri, dan mengarahkan kursor ke batang mencantumkan posisi dan jumlah di tahap tersebut. Klik batang untuk membuka kandidat pada tahap tersebut.

Grafik **Shortlisting Timeline** disembunyikan secara bawaan. Aktifkan di **Kustomisasi** bila Anda menginginkannya.

## **Hire vs Turnover**

![Batang Hire vs Turnover untuk enam bulan dengan saklar Overall dan By Department](media/dashboard-hire-vs-turnover.png)

1. Judul kartu
2. Saklar Overall dan By Department
3. Batang bulanan

Grafik mencakup enam bulan yang berakhir pada hari terakhir periode Anda. Batang hijau adalah **New Hires**, dihitung menurut tanggal bergabung. Batang merah adalah **Exits**. Baris di bawah judul menunjukkan **tingkat turnover 6 bulan**: keluar dalam enam bulan terakhir, dibagi karyawan aktif, dikali 100. Pada workspace demo nilainya 11,4%. Exits dihitung dengan helper yang sama yang digunakan laporan Turnover.

![Hire vs Turnover menurut departemen](media/dashboard-turnover-by-department.png)

1. Saklar By Department
2. Batang bertumpuk

*satu warna per departemen.*

Pada **By Department** Anda dapat beralih antara New Hires dan Exits di atas grafik.

## **Open Tickets by Priority dan Overdue Tickets**

![Batang Open Tickets by Priority dan daftar Overdue Tickets](media/dashboard-tickets.png)

1. Judul Open Tickets by Priority
2. Batang
3. Judul Overdue Tickets
4. Tiket overdue pertama

*Periode di sini diatur ke This Year.*

Kedua kartu melihat tiket helpdesk yang **dibuat dalam periode** dan masih terbuka (New, In Progress, atau On Hold). Grafik batang menunjukkan High, Medium, dan Low, dibagi menurut status. **Overdue Tickets** mencantumkan sepuluh tiket yang tenggatnya telah lewat, paling terlambat lebih dulu, dengan pemilik, penerima tugas, prioritas, dan berapa hari terlambat. Jumlah di samping judul adalah angka lengkap, bukan hanya sepuluh yang ditampilkan (13 pada tangkapan layar). Tidak ada tiket di workspace demo yang dibuat pada Desember, sehingga pada **This Month** kedua kartu kosong ("No open tickets in this period"); kami mengganti periode ke **This Year** untuk menampilkannya dengan data. Klik batang atau tiket untuk membukanya di daftar Tickets.
