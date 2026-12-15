# **Kehadiran**

Modul Attendance mencatat kapan orang benar-benar bekerja. Karyawan melakukan check-in dan check-out, catatan divalidasi dan dikoreksi, lembur dihitung, keterlambatan dan pulang awal ditandai (dengan penalti manual opsional), dan semuanya dirangkum ke dalam ringkasan harian dan bulanan. Modul ini ditemukan di sidebar di bawah **Attendance**, dengan delapan submenu (sembilan setelah Biometric Attendance diaktifkan, lihat [Biometric Devices](/hr-id/functional/v2/attendance/biometric-devices)): **Dashboard**, **My Attendances**, **Attendances**, **Attendance Requests**, **Check-in / Check-out Log**, **Late Arrival & Early Departure**, **Monthly Summary**, dan **Time Policies**.

Halaman **Attendance Rules** (sakelar check-in, pembatasan IP, biometrik, deteksi wajah, dan geofencing) berada di bawah **Settings → Attendance**, bukan di sidebar ini. Ia adalah pengaturan perusahaan sekali pakai, bukan sesuatu yang dipakai sehari-hari.

Beberapa entri tidak ditampilkan kepada semua orang. **Dashboard**, **Attendances**, dan **Monthly Summary** memerlukan izin `attendance.view_attendance` atau menjadi manajer atasan seseorang. **Late Arrival & Early Departure** juga memerlukan sakelar pelacakan aktif. **Time Policies** memerlukan `attendance.view_attendancevalidationcondition`. **My Attendances**, **Attendance Requests**, dan **Check-in / Check-out Log** terbuka untuk setiap karyawan.

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0. Tangkapan layar berasal dari perusahaan demo, "Lakeside Works Inc.". Perilaku pada halaman-halaman ini dibaca dari kode 2.4.0 (aplikasi `attendance`, dan aplikasi `biometric` untuk Biometric Devices) dan diperiksa pada halaman yang ditandai. **Tidak dijalankan pada demo:** check-in dan check-out, validasi dan persetujuan, permintaan Create Bulk, penolakan permintaan yang membuat kehadiran, dan pembatasan IP. Halaman Biometric Devices ditulis dari kode dan daftar perangkat langsung, dan tidak ada yang disimpan, diuji, diambil, atau diubah di sana. Beberapa hal dalam tangkapan layar perlu diketahui. Kartu Dashboard terbaca 0 pada hari pengambilan karena belum ada yang check-in hari itu, jadi Dashboard diambil pada **Last Month**. Monthly Summary diambil untuk tanggal 1 hingga 30 November, dan hari-hari setelah 18 November menunjukkan Absent karena data demo berhenti di sana. Pada Check-in / Check-out Log, baris teratas adalah punch dari 18 November yang tidak pernah ditutup. Tidak ada tangkapan layar daftar Allowed IPs, karena daftar itu hanya muncul setelah IP Login Restriction diaktifkan, yang akan mengubah pengaturan perusahaan.
:::

## **Apa yang baru di 2.4.0**

Jika Anda menggunakan versi lama, berikut perubahan yang akan Anda perhatikan lebih dulu.

- **Daily Work Status hilang dari sidebar.** Alamatnya kini membuka **Monthly Summary → Day-Wise**.
- **Dashboard dibangun ulang.** Ia memiliki lima kartu KPI (Checked In Today, On Time, Late Arrival, Not Checked In Today, Pending OT Requests) yang selalu menampilkan hari ini, tombol periode, panel **Customize**, dan refresh otomatis. **Attendance Percentage**, **Absence Percentage**, **Frequent Late Arrivals**, dan **Frequent Early Departures** adalah baru, dan **Top Absentees** kini menjadi **Frequent Absentees**. Grafik mengikuti pemilih tanggal, kecuali Attendance Daily Overview.
- **Auto-validasi hanya berjalan saat check-out** dan bekerja di antara minimum dan maksimum (maksimum default adalah 9 jam). Kehadiran yang dibuat manual, diimpor, atau disetujui dari permintaan tidak divalidasi otomatis.
- **Validation Condition bukan lagi satu catatan perusahaan-wide.** Bisa ada satu per shift atau kelompok shift, plus satu untuk semua shift, dan ada kolom baru **Minimum Worked Hours to Auto Approve**. Halaman Break Point lama membuka tab ini.
- **Create attendance adalah satu tanggal dan beberapa karyawan.** Rentang tanggal termasuk dalam formulir **Attendance Request** (**Create Bulk**).
- **Tab OT Attendances** mencantumkan setiap kehadiran tervalidasi dengan lembur, termasuk yang sudah disetujui.
- **My Attendances tidak memiliki cara untuk meminta koreksi.** Koreksi melalui **Attendance Requests**.
- **Attendance Requests** langsung membuat kehadiran nyata ketika hari itu belum ada. Pop-up review membandingkan nilai saat ini dan nilai yang diminta, dan ada **Bulk Approve** dan **Bulk Reject**.
- **Persetujuan diri diblokir.** Anda tidak dapat memvalidasi kehadiran Anda sendiri, menyetujui lembur Anda sendiri, atau menyetujui permintaan Anda sendiri, kecuali Anda superuser.
- **Monthly Summary** memiliki tampilan List, Day-Wise, dan Summary, rentang tanggal default tersimpan, pengelompokan, impor sheet Day-Wise, status **Half Absent** dan **Split Day**, serta **Approve OT** dan **Clear**.
- **Biometric Devices** adalah bagian baru, mencakup jenis perangkat, Test, Fetch Logs, Schedule, capture langsung, dan halaman Employees.
- **Hours Balance** tidak lagi ada di menu atau tab profil mana pun. Ia dibuka dari notifikasi.
- **Attendance Rules.** Pembatasan IP menerima alamat tunggal atau prefiks jaringan, dan geofencing kini diberlakukan pada punch web. Setiap bagian hanya ditampilkan dengan izin yang sesuai dan aplikasi yang terinstal.
- **Penjelasan baru:** urutan pemeriksaan pada punch, aturan grace time, pekerjaan terjadwal, dan tab **Penalty Account** karyawan sendiri.

## **Bagaimana modul ini tersusun**

Buka **Attendance** di sidebar. Submenu-nya adalah:

| Submenu | Untuk apa | Siapa yang melihatnya |
|---|---|---|
| Dashboard | Siapa yang hadir, siapa yang terlambat, apa yang perlu perhatian | `attendance.view_attendance`, atau manajer atasan (tim sendiri) |
| Biometric Devices | Perangkat sidik jari, kartu, dan wajah | Hanya saat aplikasi `biometric` terinstal, pengaturan aktif, dan Anda memegang `biometric.view_biometricdevices` |
| My Attendances | Catatan Anda sendiri | Semua orang |
| Attendances | Catatan semua orang: validasi, setujui lembur | `attendance.view_attendance`, atau manajer atasan |
| Attendance Requests | Koreksi | Semua orang |
| Check-in / Check-out Log | Setiap punch individual | Semua orang |
| Late Arrival & Early Departure | Catatan bertanda dan penalti | Juga memerlukan sakelar pelacakan aktif |
| Monthly Summary | Total dan grid harian | `attendance.view_attendance`, atau manajer atasan |
| Time Policies | Grace time dan kondisi validasi | `attendance.view_attendancevalidationcondition` |

**Tombol Check-In / Check-Out** ada di bilah atas setiap halaman, dan **Attendance Rules** berada di bawah **Settings → Attendance**. **Hours Balance** tidak ada di menu mana pun.

Beberapa istilah dipakai di seluruh modul:

- **Attendance** adalah catatan satu karyawan untuk satu hari, dibangun dari satu atau lebih punch.
- **Validated** berarti hari itu telah dikonfirmasi, oleh orang atau otomatis saat check-out.
- **Overtime** adalah jam kerja di atas jam minimum hari itu, dan disetujui secara terpisah.
- **Grace time** adalah toleransi sebelum check-in dihitung terlambat atau check-out dihitung pulang awal.

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [Clocking In and Out](/hr-id/functional/v2/attendance/clock-in-out) | **Bilah atas** | Tombol Check-In / Check-Out dan apa yang terjadi saat Anda mengkliknya |
| [Attendance Dashboard](/hr-id/functional/v2/attendance/dashboard) | **Attendance → Dashboard** | Siapa yang hadir, siapa yang terlambat, dan apa yang perlu perhatian |
| [Biometric Devices](/hr-id/functional/v2/attendance/biometric-devices) | **Attendance → Biometric Devices** | Perangkat sidik jari, kartu, dan wajah yang mencatat kehadiran |
| [My Attendances](/hr-id/functional/v2/attendance/my-attendances) | **Attendance → My Attendances** | Catatan kehadiran Anda sendiri |
| [Attendances](/hr-id/functional/v2/attendance/attendances) | **Attendance → Attendances** | Catatan semua orang: validasi, setujui lembur, tambah, impor |
| [Attendance Requests](/hr-id/functional/v2/attendance/attendance-requests) | **Attendance → Attendance Requests** | Koreksi dan catatan yang hilang, disetujui atau ditolak |
| [Check-in / Check-out Log](/hr-id/functional/v2/attendance/check-in-check-out-log) | **Attendance → Check-in / Check-out Log** | Setiap check-in dan check-out individual |
| [Late Arrival & Early Departure](/hr-id/functional/v2/attendance/late-early) | **Attendance → Late Arrival & Early Departure** | Catatan bertanda, penalti, dan Penalty Account karyawan |
| [Monthly Summary](/hr-id/functional/v2/attendance/monthly-summary) | **Attendance → Monthly Summary** | Tampilan List, Day-Wise, dan Summary, serta regularisasi hari |
| [Time Policies](/hr-id/functional/v2/attendance/time-policies) | **Attendance → Time Policies** | Grace time dan batas auto-validasi |
| [Attendance Rules](/hr-id/functional/v2/attendance/attendance-rules) | **Settings → Attendance → Attendance Rules** | Sakelar check-in, pelacakan keterlambatan, IP, biometrik, wajah, dan geofence |
| [Hours Balance](/hr-id/functional/v2/attendance/hours-balance) | **Tautan notifikasi (tidak di sidebar)** | Satu baris per karyawan per bulan: jam bekerja, tertunda, dan lembur |

## **Izin, secara singkat**

- **Dashboard, Attendances, Monthly Summary**: `attendance.view_attendance`, atau menjadi manajer atasan seseorang (manajer hanya melihat timnya sendiri).
- **My Attendances, Attendance Requests, Check-in / Check-out Log, dan tombol navbar**: setiap karyawan yang masuk. Dua yang pertama dibatasi pada catatan karyawan sendiri, ditambah timnya untuk manajer.
- **Membuat, mengedit, dan mengimpor kehadiran**: `attendance.add_attendance` / `attendance.change_attendance`, atau menjadi manajer atasan karyawan tersebut. Karyawan selalu dapat mengajukan permintaan tentang kehadirannya sendiri.
- **Memvalidasi, menyetujui lembur, dan menyetujui permintaan**: `attendance.change_attendance` atau menjadi manajer atasan. **Tidak pernah untuk catatan Anda sendiri**, kecuali Anda superuser.
- **Menghapus kehadiran**: `attendance.delete_attendance`.
- **Regularisasi hari pada Monthly Summary**: `attendance.change_attendance` dan karyawan berada dalam cakupan Anda. Undo hanya menghapus override yang Anda buat.
- **Late Arrival & Early Departure**: `attendance.view_attendancelatecomeearlyout` atau menjadi manajer, dan sakelar pelacakan harus aktif agar entri sidebar muncul.
- **Menambah penalti**: tombol muncul untuk `base.change_penaltyaccounts` atau manajer, tetapi penyimpanan memerlukan `leave.change_availableleave`, karena mengubah saldo cuti.
- **Time Policies**: `attendance.view_attendancevalidationcondition` untuk melihatnya, dan izin `add_` / `change_` pada grace times dan validation conditions untuk mengubahnya.
- **Biometric Devices**: lihat izin pada halaman [Biometric Devices](/hr-id/functional/v2/attendance/biometric-devices) (`biometric.view_/add_/change_/delete_biometricdevices`, dan `biometric.view_/add_/delete_biometricemployees` untuk halaman Employees).
- **Attendance Rules**: setiap bagian memiliki izinnya sendiri (lihat [Attendance Rules](/hr-id/functional/v2/attendance/attendance-rules)).
