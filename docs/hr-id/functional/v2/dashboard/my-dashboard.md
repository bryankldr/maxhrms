# **Dasbor Saya**

**Dasbor Saya** adalah halaman pribadi: kehadiran, permintaan cuti, tugas, dan tujuan Anda sendiri.

Bila Anda bukan manajer, pengguna HR, atau administrator, **Dashboard** mengarahkan Anda ke **Dasbor Saya**. Siapa pun yang memiliki catatan karyawan juga dapat membukanya dengan tombol **Dasbor Saya** pada dasbor utama. Halaman ini hanya tentang Anda. Anda tidak dapat melihat data orang lain di sini, dan tidak ada tombol Kustomisasi.

![Dasbor Saya dengan empat kartu, ringkasan kehadiran bulanan, dan panel samping](media/my-dashboard-overview.png)

1. Judul dan tanggal
2. Tombol periode
3. Empat kartu
4. Ringkasan Kehadiran Bulanan
5. Panel Announcements

*Periode adalah This Month dan halaman diambil pada 2 Desember ketika belum ada yang di workspace demo yang absen, sehingga kartu Present bernilai 0.*

Tombol periode yang sama berada di atas. Di sini mereka menentukan hari apa yang dihitung kartu. Kartu adalah tautan:

- **Present** menghitung catatan kehadiran Anda dalam periode, dengan lencana biru untuk berapa banyak yang terlambat. Hanya muncul ketika absen masuk diaktifkan untuk perusahaan Anda.
- **Pending Leave Requests** menghitung permintaan cuti Anda yang menunggu persetujuan.
- **Assigned Tasks** menghitung tugas terbuka Anda yang perlu dilakukan atau sedang berjalan. Hanya muncul ketika aplikasi Project terinstal.
- **Open Goals** menghitung objektif aktif Anda di Performance.

## **Ringkasan Kehadiran Bulanan**

![Ringkasan kehadiran bulanan dengan pemilih bulan, total, jam, dan kalender](media/my-dashboard-calendar.png)

1. Pemilih bulan
2. Total harian
3. Jam
4. Kalender
5. Setengah hari

*Kami kembali satu bulan ke November, karena ringkasan Desember baru menghitung satu hari sejauh ini (1 Desember).*

Kartu ini memiliki **pemilih bulan sendiri**, dengan panah. Tombol periode di atas tidak mengubahnya. Anda dapat kembali ke bulan-bulan sebelumnya, tetapi tidak ke depan melewati bulan berjalan.

- **Baris total** menampilkan Present, Absent / Missing Out / Short Hours, Paid Leave, Unpaid Leave, Week Off, Holiday, dan Total Days.
- **Baris jam** menampilkan Worked, Regular, dan Overtime untuk bulan tersebut. Ketika lembur menunggu persetujuan, baris kecil di bawah angka Overtime menyatakannya (pada November tertulis "Pending Approval 13h 18m").
- **Kalender** mewarnai setiap hari: Present (penuh), Split Day (dua paruh), Absent, Paid Leave, Unpaid Leave, Week Off, Holiday, dan Upcoming. Hari hadir juga menampilkan waktu absen masuk dan absen pulang serta jam kerja. Tag kecil (OT, HO untuk Holiday Overtime, dan WO untuk Week Off Overtime) menandai hari lembur. Legenda berada di bawah kalender.

Hari dengan jam lebih sedikit dari yang diperlukan dibelah dua, ditampilkan setengah hijau dan setengah merah, dan dihitung 0,5 hadir dan 0,5 absen dalam total. Pada tangkapan layar, 17 November adalah hari seperti itu, dan total Present terbaca 11,5 bukan angka bulat. Pada salinan uji sebelumnya ini juga sebabnya kartu **Present** di atas dapat mengatakan 1 sementara ringkasan mengatakan 0,5: kartu menghitung catatan kehadiran, dan ringkasan menghitung hari.

## **Panel di sebelah kanan**

![Panel Announcements, Birthdays, dan Upcoming Holidays](media/my-dashboard-side-panels.png)

1. Announcements
2. Birthdays
3. Upcoming Holidays

*My Interviews tidak ada pada gambar; lihat di bawah.*

- **Announcements** menampilkan pengumuman aktif. Pada workspace demo daftar berbeda-beda antar orang (satu karyawan biasa melihat 1 pengumuman, sementara Dasbor Saya administrator menampilkan 5), sehingga daftar ini tampaknya difilter untuk yang ditujukan kepada Anda. Panel dasbor utama menampilkan semua 7 untuk semua orang.
- **My Interviews** hanya muncul bila Anda ditugaskan sebagai pewawancara. Mencantumkan kandidat, tanggal, dan waktu, dan menulis **Today** untuk hari ini. Tidak ada pengguna staging yang menjadi pewawancara, sehingga panel tersembunyi untuk semua mereka dan kami tidak memiliki tangkapan layar baru. Deskripsi ini berasal dari salinan uji sebelumnya.
- **Birthdays** mencantumkan ulang tahun dari hari ini hingga akhir bulan. Panel menyembunyikan diri bila ulang tahun dibatasi.
- **Upcoming Holidays** mencantumkan hari libur dalam 30 hari ke depan, dengan berapa hari lagi masing-masing. Tertulis "No upcoming holidays" bila tidak ada.

## **Beralih kembali**

Orang yang dapat melihat dasbor analitik mendapat tombol **Admin Dashboard** di samping tombol periode.

![Dasbor Saya untuk administrator dengan tombol Admin Dashboard](media/my-dashboard-admin-switch.png)

1. Tombol Admin Dashboard
2. Kartu
