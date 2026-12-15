# **Aturan Kehadiran**

Aturan Kehadiran menampung saklar tingkat perusahaan untuk cara penandaan kehadiran. Ini adalah pengaturan perusahaan yang dilakukan sekali, bukan sesuatu yang digunakan setiap hari.

![Halaman pengaturan Aturan Kehadiran](media/attendance-rules.png)

*Sakelar tingkat perusahaan untuk cara penandaan kehadiran.*

**Settings → Attendance → Attendance Rules** menampung saklar di bawah ini, **per perusahaan** (perusahaan yang sedang dipilih). Setiap bagian hanya ditampilkan jika Anda memiliki izin terkait, dan tiga bagian terakhir hanya muncul ketika aplikasi opsionalnya terpasang.

- **Enable Check In/Check Out**: menampilkan tombol di navbar. Mengubahnya memerlukan `attendance.change_attendancegeneralsetting`.
- **At-Work Tracker**: penghitung jam kerja langsung pada tombol. Aktif secara bawaan.
- **Track Late Arrival & Early Departure** (memerlukan `base.view_tracklatecomeearlyout`): saklar utama untuk penanda tersebut. Aktif secara bawaan. Jika nonaktif, tidak ada penanda baru yang dibuat dan entri sidebar disembunyikan.
- **IP Login Restriction** (memerlukan `attendance.add_attendance`): jika aktif, daftar **Allowed IPs** muncul.
- **Activate Biometric Attendance**: menambahkan submenu **Biometric Devices** di bawah Attendance (memerlukan aplikasi `biometric`). Bagian ini tampil dengan `base.view_biometricattendance`, tetapi mengaktifkannya memerlukan `base.add_biometricattendance`. Lihat [Perangkat Biometrik](/hr-id/functional/v2/attendance/biometric-devices).
- **Enable Face Detection**: memungkinkan karyawan menandai kehadiran dengan wajah (memerlukan aplikasi `facedetection`). Di web hanya ada saklar ini dan formulir pengaturan kecil. Karyawan mendaftarkan wajah dan menandai kehadiran melalui wajah menggunakan aplikasi seluler MAX HRMS, yang menggunakan API aplikasi tersebut. Tidak ada halaman pendaftaran wajah di browser.
- **Geofencing**: atur **Latitude**, **Longitude**, dan **Radius in Meters**, aktifkan dengan **Start**, lalu **Save** (memerlukan aplikasi `geofencing`). Geofence milik perusahaan mengesampingkan geofence global.

**Allowed IPs**: **Create** membuka **Add Allowed IPs**, di mana **Allowed IP Addresses or Network Prefixes** menerima alamat tunggal atau prefiks jaringan seperti `192.168.1.0/24` (IPv4 atau IPv6). Masukkan satu per baris, atau dipisahkan koma **dan spasi**. Duplikat ditolak. Mengaktifkan pembatasan dengan **daftar kosong memblokir semua absensi**.
