# **Absen Masuk dan Absen Pulang**

Karyawan absen masuk dan absen pulang dengan tombol di bilah atas setiap halaman. Halaman ini menjelaskan apa yang dilakukan setiap klik dan pemeriksaan mana yang berjalan lebih dulu.

![Tombol Check-In di bilah atas](media/navbar-check-in.png)

*Tombol Check-In / Check-Out berada di bilah atas setiap halaman.*

Tombol ini berada di bilah atas pada setiap halaman, sehingga tidak ada yang perlu membuka modul Attendance untuk absen. Tombol hanya muncul ketika **Enable Check In/Check Out** diaktifkan di Attendance Rules untuk perusahaan tersebut. Jika saklar nonaktif, mengkliknya hanya menjelaskan bahwa fitur belum diaktifkan.

- **Check-In** memulai absensi baru dan membuat data kehadiran hari itu jika belum ada. Shift, jenis kerja, dan jam minimum disalin dari shift karyawan untuk hari tersebut. Jika karyawan absen masuk lagi di hari yang sama (setelah istirahat), check-out sebelumnya dihapus dan tanda **Early Departure** yang ditimbulkannya juga dihapus. Ini diperlakukan sebagai satu hari kerja yang berlanjut.
- **Check-Out** menutup absensi yang terbuka, menjumlahkan semua absensi hari itu untuk mendapatkan jam kerja, menghitung lembur (jam kerja dikurangi jam minimum hari), dan memeriksa apakah hari tersebut dapat divalidasi secara otomatis (lihat [Kehadiran](/hr-id/functional/v2/attendance/attendances)).
- Dengan **At-Work Tracker** aktif, tombol menampilkan penghitung hh:mm:ss langsung untuk waktu kerja hari ini. Mengarahkan kursor menampilkan kata Check-In atau Check-Out sebagai gantinya.
- **Late Arrival** diperiksa **hanya pada check-in pertama hari itu**. Check-in berikutnya di hari yang sama tidak pernah membuatnya. Pemeriksaan membandingkan waktu check-in (detik diabaikan) dengan mulai shift, setelah memberi toleransi **grace time**. **Early Departure** diperiksa pada setiap check-out. Keduanya hanya dicatat selama **Track Late Arrival & Early Departure** aktif.
- **Grace time**: grace time shift sendiri mengalahkan bawaan perusahaan. Shift yang memiliki grace time sendiri yang tidak aktif, atau tidak diizinkan untuk event tersebut (check-in atau check-out), mendapat **tidak ada** toleransi sama sekali. Bawaan tidak digunakan sebagai gantinya.
- **Shift malam** (shift yang berakhir sebelum dimulai) bekerja sebagai jendela siang-ke-siang. Check-in sebelum pukul 12:00 termasuk ke shift **kemarin**. Check-in pada atau setelah tengah hari memulai hari shift baru.
- Karyawan shift siang yang lupa check-out dan melakukannya keesokan pagi tidak mendapat tanda Early Departure, karena tanggal kehadirannya bukan lagi hari ini.

## **Pemeriksaan sebelum absensi diterima**

Setiap klik melewati pemeriksaan berikut secara berurutan, dan kegagalan pertama menghentikannya:

1. **Enabled.** Check-in harus diaktifkan untuk perusahaan.
2. **Pembatasan IP**, jika aktif. Jaringan harus ada dalam daftar yang diizinkan (lihat [Aturan Kehadiran](/hr-id/functional/v2/attendance/attendance-rules)).
3. **Geofencing**, jika aktif. Browser harus membagikan lokasinya, dan lokasi tersebut harus berada di dalam area yang diizinkan. Jika browser tidak memberikan lokasi, absensi ditolak ("Could not verify your location").
4. **Profil.** Karyawan harus memiliki catatan informasi kerja (hanya check-in).

Absensi yang datang dari perangkat biometrik melewati dua pemeriksaan pertama.

## **Cara lain kehadiran dicatat**

Perangkat biometrik, deteksi wajah, dan geofencing (ketika aplikasi opsional terpasang) membuat catatan kehadiran yang sama, sehingga validasi, lembur, pelacakan keterlambatan, dan ringkasan berlaku sama apa pun sumbernya. Dua tugas terjadwal membantu:

- **Auto Punch-Out** berjalan setiap 5 menit. Untuk jadwal shift dengan auto punch-out aktif (diatur pada shift, di Settings), siapa pun yang masih absen masuk setelah waktu batasnya di-check-out pada waktu tersebut. Aturan check-out normal berjalan, sehingga lembur dan validasi tetap diterapkan.
- **Catatan kerja harian** dibuat setiap 30 menit dan pada pukul 00:30 untuk setiap karyawan dengan shift. Mereka memberi makan regularisasi di Monthly Summary (lihat [Ringkasan Bulanan](/hr-id/functional/v2/attendance/monthly-summary)).
