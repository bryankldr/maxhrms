# **Kehadiran**

Kehadiran adalah daftar kehadiran semua karyawan yang ditujukan untuk HR, tempat hari-hari divalidasi dan lembur disetujui.

**Attendance → Attendances** adalah daftar kehadiran semua karyawan yang ditujukan untuk HR. Pengguna dengan `attendance.view_attendance` melihat semua orang, dan manajer pelapor melihat timnya. Halaman ini memiliki tiga tab, masing-masing dengan bilah pencarian, filter, dan tindakan sendiri serta lencana hitungan:

- **Attendance To Validate**: kehadiran yang belum tervalidasi.
- **OT Attendances**: kehadiran tervalidasi yang memiliki lembur. **Baris yang lemburnya sudah disetujui tetap berada di tab ini**, dengan tombol **Approved** yang teredup.
- **Validated Attendances**: semua yang sudah tervalidasi.

![Daftar Kehadiran dengan tiga tabnya](media/attendances-list.png)

*Daftar Kehadiran, dengan satu tab untuk setiap tahap.*

Kolom bawaan adalah **Employee**, **Date**, **Check-In**, **Check-Out**, **Shift**, dan **At Work**. Tab OT menambahkan **Overtime** dan menandai lembur di bawah minimum. Kolom lain dapat ditambahkan dari pemilih kolom.

- **Search / Filter**: panel filter memiliki **Work Info** (karyawan, departemen, jabatan, manajer pelapor, perusahaan, shift, jenis kerja, lokasi kerja), **Attendance** (tanggal, jam minimum, dan saklar **Validated?**, **On Time?**, **OT Approved?**) serta **Advanced** (rentang tanggal, at-work lebih besar atau lebih kecil dari, dan pembangun tambah-filter).
- **Group By**: Karyawan, Tanggal Kehadiran, Shift, Jenis Kerja, Jam Minimum, Negara, Manajer Pelapor, Departemen, Jabatan, Jenis Ketenagakerjaan, dan Perusahaan.
- **Klik baris** membuka pop-up **Details** dengan tanggal, check-in dan check-out beserta tanggalnya, shift, jenis kerja, jam minimum, at-work, lembur, dan daftar absensi hari itu, dengan panah sebelumnya/berikutnya.

## **Memvalidasi dan menyetujui lembur**

![Tab OT Attendances](media/overtime-tab.png)

*Tab OT Attendances, dengan tombol Approve Overtime per baris.*

- **Validate** (tanda centang hijau pada baris, atau massal dari **Actions** di tab To Validate) mengonfirmasi hari tersebut. Karyawan diberitahu. Baris yang memiliki permintaan koreksi yang tertunda tidak dapat divalidasi dari sini sampai permintaan tersebut diproses.
- **Approve Overtime** (tanda centang ganda pada baris, atau massal dari **Actions** di tab OT) menyetujui lembur hari tersebut. Tombol berwarna hijau ketika lembur memenuhi minimum, kuning ("Approve Overtime (OT < min.OT)") ketika di bawah minimum, dan abu-abu setelah disetujui.
- **Anda tidak dapat memvalidasi kehadiran Anda sendiri, menyetujui lembur Anda sendiri, atau menyetujui permintaan Anda sendiri.** Hanya superuser yang dikecualikan. Tindakan massal melewati baris tersebut dan melaporkan berapa yang berhasil dan gagal.
- Baris tervalidasi hanya menawarkan Edit dan Delete. Tidak ada tombol batal-validasi.

## **Apa yang terjadi secara otomatis**

- **Validasi otomatis terjadi saat check-out, dan hanya saat itu.** Hari tersebut divalidasi ketika jam kerja **tidak melebihi** *Maximum Worked Hours to Auto Approve* dan, jika minimum diatur, **tidak di bawah** *Minimum Worked Hours to Auto Approve*. Tanpa kondisi yang dikonfigurasi, maksimumnya **9 jam** dan tidak ada minimum. Jadi hari biasa membersihkan dirinya sendiri, sementara hari yang tidak biasa panjang (atau pendek) menunggu di sini untuk ditinjau oleh orang. Kehadiran yang dibuat manual, diimpor, atau disetujui dari permintaan **tidak** divalidasi otomatis.
- **Lembur** adalah jam kerja dikurangi jam minimum hari tersebut. Jika **Maximum Allowed Overtime Per Day** diatur, lembur di atasnya dipotong ke batas itu terlebih dahulu. Kemudian, jika **Auto Approve OT** aktif dan lembur mencapai **Minimum Hour to Approve Overtime**, lembur langsung disetujui. Jika tidak, lembur menunggu di tab OT. Tanpa kondisi yang dikonfigurasi tidak ada batas pemotongan dan tidak ada persetujuan otomatis.
- **Jam minimum** shift direset menjadi 00:00 untuk hari libur atau cuti perusahaan. Jam yang dikerjakan pada hari tersebut dihitung seluruhnya sebagai lembur.
- Kondisi-kondisi tersebut diatur di [Kebijakan Waktu](/hr-id/functional/v2/attendance/time-policies).

## **Membuat kehadiran secara manual**

![Formulir Tambah Kehadiran](media/attendance-create.png)

*Menambahkan kehadiran untuk beberapa karyawan pada satu tanggal.*

**Create** membuka **Add Attendances** dan menambahkan kehadiran untuk **satu tanggal dan satu atau lebih karyawan** (kolom Employees dimulai dengan diri Anda terpilih). Formulir menerima satu set waktu shift, check-in, dan check-out serta jam kerja, dan menyimpan satu catatan per karyawan yang dipilih. Tanggal di masa depan tidak diperbolehkan. Jika salah satu karyawan yang dipilih sudah memiliki kehadiran pada hari itu, tidak ada yang disimpan dan pesannya menyebutkan namanya ("Already attendance exists for …"). Label **Batch Attendance** opsional (yang sudah ada atau nama baru) mengelompokkan catatan. Kotak centang **Attendance Validate** memvalidasi catatan tersebut sekaligus.

Untuk mengisi **rentang tanggal**, gunakan **Create Bulk** di Permintaan Kehadiran (lihat [Membuat permintaan](/hr-id/functional/v2/attendance/attendance-requests#making-a-request)).

**Edit** memiliki kolom yang sama. Kotak centang **Overtime Approve** hanya muncul ketika lembur sudah disetujui, atau ketika ada lembur yang mencapai minimum pada hari tervalidasi.

## **Impor dan ekspor**

**Actions → Import** membuka **Import Attendances** dengan tautan **Download Template**. File (xlsx atau csv) memerlukan kolom **Badge ID, Shift, Work type, Attendance date, Check-in date, Check-in, Check-out date, Check-out, Worked hour, Minimum hour**. Tanggal berformat YYYY-MM-DD dan waktu HH:MM:SS. Sebuah baris ditolak, beserta alasannya, ketika badge atau shift atau jenis kerja tidak dikenal, tanggal atau waktu salah format, check-out sebelum check-in, **tanggalnya hari ini atau di masa depan**, atau karyawan sudah memiliki kehadiran pada hari itu (baris dilewati, tidak pernah ditimpa). Baris yang valid disimpan, dan hasilnya menunjukkan berapa yang dibuat dan berapa yang gagal, dengan file kesalahan untuk diunduh. Baris yang diimpor tidak divalidasi.

**Actions → Export** memungkinkan Anda memilih kolom yang diekspor (filter saat ini tetap berlaku) dan mengunduh **Attendance Report**.
