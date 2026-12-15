# **Ringkasan Bulanan**

Ringkasan Bulanan menjawab "bagaimana kehadiran semua orang pada periode ini?" Halaman ini juga menggantikan halaman Daily Work Status yang lama.

**Attendance → Monthly Summary** menjawab "bagaimana kehadiran semua orang pada periode ini?" Halaman ini tersedia dengan `attendance.view_attendance` (semua orang) atau bagi manajer pelapor (tim mereka). Ada tiga tampilan, dipilih dengan tombol di kanan atas (pilihan diingat): **List**, **Day-Wise**, dan **Summary**.

## **Rentang tanggal dan filter**

- Pemilih Dari / Sampai menetapkan periode. Pengaturan **Default Date Range** (disimpan untuk Anda) memilih apa yang dibuka: **This month**, **Previous month**, **Company pay period** (dari pengaturan Payroll), atau **Custom cycle** dengan **Start Day** (misalnya start day 15 berjalan 15 Okt hingga 14 Nov). Pilih **Save And Apply**.
- Bilah filter memiliki pencarian, **Name or Badge ID**, **Employee**, **Department**, **Job Position**, **Shift**, dan **Work Type**, serta di Advanced: **Company**, **Reporting Manager**, **Employee Tag**, dan **Active**. Group By dapat bertingkat beberapa level, dengan **Collapse All / Expand All**.
- **Export XLSX** mengekspor filter saat ini, atau hanya baris yang dicentang.

## **Tampilan List**

![Ringkasan Bulanan, tampilan List](media/monthly-summary-list.png)

*Tampilan List: satu baris per karyawan.*

Satu baris per karyawan: **Employee**, **Badge ID**, **Department**, **Present**, **Absent** (juga menghitung check-out yang hilang dan hari pendek), **Paid Leave**, **Unpaid Leave**, **Working Days**, **Week Off**, **Holiday**, **Conflicts**, **Worked**, **Regular**, dan **Overtime** (arahkan kursor untuk rincian lembur reguler, akhir pekan, dan libur). Pemilih kolom menampilkan atau menyembunyikan kolom.

Cara hari dihitung: jam kerja dibandingkan dengan jam minimum hari (dikurangi grace time aktif bawaan perusahaan). Pada atau di atasnya adalah **Present** (1 hari), pada atau di atas setengahnya adalah **setengah hari** (0.5), dan di bawah itu dihitung sebagai **Absent / Short Hours**. Hari kerja mengecualikan libur dan cuti perusahaan. **Conflict** adalah hari yang memiliki kehadiran dan cuti yang disetujui sekaligus, atau absensi yang hilang atau tumpang tindih. Kerja pada hari libur atau akhir pekan dihitung sebagai lembur, bukan konflik.

## **Tampilan Summary**

![Ringkasan Bulanan, tampilan Summary](media/monthly-summary-summary.png)

*Tampilan Summary.*

Dasbor periode: donat **Attendance Mix** dengan total **Worked** di tengah, kartu KPI (**Employees**, **Working Days**, **Present**, **Absent / Short Hours**, **Paid Leave**, **Unpaid Leave**, **Week Off**, **Holidays**, **Conflicts**), dan temuan seperti "n karyawan di bawah kehadiran 60%", "n konflik perlu ditinjau", dan departemen dengan rasio ketidakhadiran tertinggi.

## **Tampilan Day-Wise**

![Ringkasan Bulanan, tampilan Day-Wise](media/monthly-summary-daywise.png)

*Grid Day-Wise: satu baris per karyawan, satu kolom per hari.*

Grid dengan satu baris per karyawan dan satu kolom per tanggal, untuk maksimal **62 hari** sekaligus. Legenda adalah **Present (P)**, **Split Day** (misalnya P/SH), **Absent / Short Hours (A / SH)**, **Paid Leave (PL)**, **Unpaid Leave (UL)**, **Week Off**, **Holiday (H)**, **Worked On A Week Off Or Holiday (OT)**, **Upcoming**, dan titik untuk **Conflict**. Ini menggantikan kalender **Daily Work Status** yang lama, yang alamatnya kini membuka tampilan ini.

## **Memperbaiki hari (regularisasi)**

![Kalender bulan seorang karyawan](media/regularise-calendar.png)

*Kalender bulan seorang karyawan. Setiap hari menampilkan waktu dan jam kerjanya.*

Mengklik **nama karyawan** membuka kalender bulan karyawan tersebut, dengan total periode dan jam **Worked**, **Regular**, serta **Overtime** di atas, dan check-in, check-out, serta jam pada setiap hari. Mengklik **hari** membuka panel untuk hari itu saja. Ctrl/Shift-klik memilih beberapa hari untuk diubah bersamaan. Ini memerlukan `attendance.change_attendance` untuk karyawan yang Anda kelola.

Regularisasi **tidak** mengubah catatan kehadiran atau cuti. Regularisasi menyimpan keputusan terpisah untuk karyawan dan tanggal tersebut, yang mengesampingkan hasil perhitungan dalam setiap ringkasan mulai saat itu. Pilihannya adalah **Full Present**, **Half Day**, **Half Absent**, **Partial Hours** (meminta jam), **Absent**, **Paid Leave**, **Unpaid Leave**, **Holiday**, **Week Off**, **Split Day** (dua setengah hari berbeda), **Approve OT** (menyetujui lembur libur atau akhir pekan yang memenuhi minimum), dan **Clear** (menghapus override, dan membatalkan persetujuan lembur yang telah disetujuinya). Jam hari juga dapat diedit langsung. Itu juga disimpan terpisah, dan absensi aslinya tetap disimpan.

- **Bulk override** (tampilan List): centang karyawan, pilih status dan rentang Dari / Sampai. Hari yang sudah memiliki nilai tersebut dilewati. Tautan **Undo** kemudian hanya menghapus override yang **Anda** buat atau ubah terakhir, tidak pernah milik kolega.
- **Import Day-Wise Sheet**: **Download The Day-Wise Template**, isi satu baris per karyawan dan satu kolom per tanggal dengan kode **P, HD, HA, A, PL, UL, WO, H** (SH dan PH ditampilkan tetapi hanya-baca), lalu **Upload A File**. Hanya sel yang berubah yang diterapkan. Impor total-per-karyawan yang lebih lama sudah usang.
