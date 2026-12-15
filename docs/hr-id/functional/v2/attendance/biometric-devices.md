# **Perangkat Biometrik**

Perangkat Biometrik mengelola perangkat sidik jari, kartu, dan wajah yang mencatat kehadiran tanpa siapa pun menekan tombol di bilah atas. Halaman ini ditulis dari kode aplikasi `biometric` dan daftar perangkat yang aktif. Tidak ada yang disimpan, diuji, diambil, atau diubah.

![Halaman Perangkat Biometrik](media/biometric-devices.png)

*Halaman Perangkat Biometrik, satu kartu per perangkat.*

**Attendance → Biometric Devices** mengelola perangkat sidik jari, kartu, dan wajah yang mencatat kehadiran tanpa siapa pun menekan tombol navbar. Halaman ini menempati posisi kedua di sidebar, tepat setelah **Dashboard**, dan hanya muncul ketika **ketiga** kondisi berikut terpenuhi:

- aplikasi opsional `biometric` terpasang,
- **Activate Biometric Attendance** diaktifkan di **Attendance Rules** untuk perusahaan tersebut, dan
- Anda memiliki `biometric.view_biometricdevices`.

Jika saklar nonaktif, setiap alamat biometrik dialihkan dengan pesan "Please activate the biometric attendance feature in the settings menu."

**MAX HRMS hanya menarik data dari perangkat.** Sistem membaca absensinya melalui **Fetch Logs** manual, pada jadwal, atau melalui live capture. Tidak ada alamat push atau webhook untuk dipanggil perangkat.

## **Halaman**

Halaman ini hanya memiliki tampilan kartu. Setiap kartu menampilkan **Name** perangkat, **Device Type**-nya, dan untuk ZKTeco serta COSEC, **Machine IP** dan **Port No**. Anviz menampilkan **API Url**-nya. Halaman dibuka dengan filter **Active: True**, sehingga perangkat yang diarsipkan disembunyikan. Garis berwarna dan legenda menandai **Not-Connected** (merah), **Scheduled** (biru), dan **Live Capture** (oranye). Meski namanya, warna merah tidak berarti koneksi gagal. Artinya perangkat tidak dalam mode live capture, dan mengklik legenda tidak memfilter apa pun.

- **Search** mencari nama perangkat. **Filter** menawarkan **Device Type**, **Active**, **Is Scheduled**, dan **Is Live**, plus pembangun tambah-filter (Name, Machine IP, Port No, Last Fetch Date, Created At).
- Pada setiap kartu: **Test**, **Schedule** (atau **Unschedule**), **Employee** (ZKTeco dan COSEC), dan saklar **Activate live capture mode** (ZKTeco dan COSEC). Kotak centang memilih kartu untuk **Actions → Fetch Logs** massal.
- Menu tiga titik pada kartu memiliki **Edit**, **Fetch Logs**, **Archive** (atau **Un-Archive**), dan **Delete**. Delete bersifat permanen dan juga menghapus pemetaan karyawan perangkat.
- **Create** (memerlukan `biometric.add_biometricdevices`) menambahkan perangkat.

![Menu kartu perangkat](media/device-menu.png)

*Menu tiga titik pada kartu.*

## **Menambahkan perangkat**

![Formulir tambah perangkat](media/add-device.png)

*Formulir setelah memilih jenis perangkat. Judulnya tertulis "Edit Biometric Devices" meski sedang menambah.*

Formulir selalu meminta **Name**, **Device Type**, dan **Device Direction**. Kolom lainnya muncul setelah jenis dipilih:

| Device Type | Fields | Required |
|---|---|---|
| **ZKTeco / eSSL Biometric** | Machine Ip, Port No, Password | ketiganya. Password harus berupa bilangan bulat (bawaan 0). |
| **Matrix COSEC Biometric** | Machine Ip, Port No, Username, Password | keempatnya |
| **Dahua Biometric** | Machine Ip, Port No, Username, Password | keempatnya |
| **Anviz Biometric** | Request ID, API Url, API Key, API Secret | keempatnya. Menyimpan akan menghubungi layanan Anviz untuk masuk, dan gagal dengan "Authentication failed. Please check your API Url , API Key and API Secret." jika tidak dapat terhubung. |
| **e-Time Office** | API Url (terisi otomatis dengan alamat standar), Username, Password | tidak ada yang wajib |

**Device Direction** adalah **In Device**, **Out Device**, **Alternate In/Out Device**, atau **System Direction(In/Out) Device** (bawaan). Mengedit perangkat memerlukan `biometric.add_biometricdevices`, bukan hanya izin ubah. Password dan API secret disimpan sebagai teks biasa.

## **Test, Fetch Logs, Schedule, dan live capture**

Setiap hasil muncul sebagai pesan pop-up.

- **Test** memeriksa koneksi ("ZKTeco test connection successful.", atau "Double-check the provided IP, Port, and Password."). Pada perangkat ZKTeco atau COSEC, tes yang berhasil juga **memetakan karyawan secara otomatis**. Setiap karyawan aktif yang **Badge ID**-nya sama dengan user ID yang sudah ada di perangkat mendapat pemetaan. Ini satu-satunya pemetaan otomatis.
- **Fetch Logs** menarik absensi perangkat sekarang dan melaporkan "Biometric attendance logs fetched successfully. Total records: n". **Actions → Fetch Logs** massal pada kartu yang dicentang hanya berlaku untuk ZKTeco / eSSL, dan menyatakannya untuk jenis lain.
- **Schedule** membuka **Schedule Biometric Device..** dengan **Interval Duration** (HH:MM, bukan 00:00) dan **Save**. Kartu kemudian tampil sebagai **Scheduled**, dan **Unschedule** (dengan konfirmasi) menghentikannya. Satu tugas memeriksa setiap perangkat **setiap menit**, dan mengambil perangkat yang intervalnya sudah lewat, sehingga interval terpendek yang sebenarnya sekitar satu menit.
- **Activate live capture mode** (ZKTeco dan COSEC, memerlukan `biometric.change_biometricdevices`) mengalirkan absensi saat terjadi. Mode ini mematikan penjadwalan, dan penjadwalan mematikannya. Listener berjalan di proses server web. Restart menghentikannya sementara saklar masih tampak aktif.

![Pop-up Schedule Biometric Device](media/schedule-device.png)

*Menjadwalkan perangkat.*

## **Karyawan pada perangkat**

Perangkat hanya mencatat absensi untuk orang yang dikenalnya. **Employee** pada kartu membuka halaman **Employees** perangkat tersebut (memerlukan `biometric.view_biometricemployees`), yang memetakan orang di MAX HRMS ke user di perangkat.

- Halaman **ZKTeco** dan **COSEC** membaca perangkat secara langsung. Jika perangkat tidak dapat dijangkau, Anda dikembalikan ke daftar perangkat dengan pesan "Failed to establish a connection. Please verify the accuracy of the IP Address , Port No. and Password of the device." **Add** membuka **Add Employee**, di mana Anda memilih karyawan dan MAX HRMS **membuat user di perangkat fisik**. Pada ZKTeco user ID perangkat dimulai dari 1000. Pada COSEC user ID adalah **Badge ID** karyawan, dan orang tanpa badge yang dapat digunakan gagal tanpa pesan. **Delete** menghapus user **dari perangkat** maupun pemetaannya. User COSEC juga dapat diedit (nama, aktif, VIP, tanggal akhir masa berlaku, bypass biometrik) dan diberi face recognition.
- Halaman **Dahua** dan **e-Time Office** hanya menyimpan pemetaan. **Add** (Dahua) membuat user kartu di perangkat dengan **Card Number**, **User ID**, **Card Status**, **Card Type**, **Password**, dan tanggal berlaku. **Map Employee** menautkan karyawan ke user yang sudah ada di perangkat, berdasarkan **User ID** (Dahua) atau **Emp Code** (e-Time Office). **Delete** hanya menghapus pemetaan di MAX HRMS.
- **Anviz** tidak memerlukan pemetaan. MAX HRMS mencocokkan **Badge ID** dengan nomor karyawan Anviz.

![Halaman Employees perangkat Dahua](media/device-employees.png)

*Halaman Employees perangkat Dahua.*

## **Bagaimana absensi menjadi kehadiran**

Setiap absensi melewati pemeriksaan check-in dan check-out yang sama seperti tombol navbar. Aturan shift dan shift malam, lembur, validasi, tanda terlambat dan kepulangan awal, serta catatan harian semuanya berlaku, dan pembatasan IP dilewati. Waktu absensi berasal dari perangkat. User yang tidak terpetakan diabaikan tanpa pesan.

- **ZKTeco / eSSL**: hanya menyimpan absensi yang lebih baru daripada penanda fetch terakhir perangkat. **In Device** dan **Out Device** memaksa arah setiap absensi. **System** dan **Alternate** menggunakan tipe absensi perangkat, sehingga **Alternate** sebenarnya tidak bergantian.
- **Anviz**: menghormati keempat arah, dan **Alternate** melakukan check-in ketika karyawan tidak memiliki check-in terbuka hari ini, jika tidak melakukan check-out.
- **Matrix COSEC**: kode event perangkat menentukan masuk atau keluar. **Device Direction** diabaikan.
- **Dahua** dan **e-Time Office**: absensi dianggap **check-out setiap kali karyawan memiliki check-in terbuka**, jika tidak dianggap check-in. **Device Direction** diabaikan. Karena itu check-out yang terlupakan membuat absensi pertama hari berikutnya menjadi check-out.

Hal yang perlu diketahui:

- Penanda fetch terakhir disimpan **sebelum** absensi diproses, sehingga absensi yang gagal diproses tidak dicoba lagi.
- Penanda merah **Not-Connected** berarti "tidak dalam live capture". Tidak mengatakan apa pun tentang apakah perangkat merespons.
- Dua perangkat COSEC yang menggunakan ID referensi yang sama dapat bertabrakan, karena absensi COSEC dicocokkan tanpa perangkat.
