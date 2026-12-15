# **Saldo Jam**

Saldo Jam menyimpan satu baris per karyawan per bulan, dengan jam kerja, jam tertunda, dan jam lembur.

![Halaman Saldo Jam](media/hours-balance.png)

*Saldo Jam, dikelompokkan per bulan, dengan deretan tombol pada setiap karyawan.*

Halaman **Hours Balance** menyimpan satu baris per karyawan per bulan. Halaman ini **tidak ada di sidebar maupun di profil karyawan** pada versi ini. Halaman dibuka dari notifikasi yang diterima karyawan ketika lembur mereka disetujui, atau di `/attendance/attendance-overtime-view/`.

Kolomnya adalah **Employee**, **Worked Hours**, **Hours to Validate**, **Pending Hours**, **Overtime Hours**, dan **Not Approved OT Hours**. **Month** dan **Year** dapat ditambahkan. Halaman dibuka dengan filter tahun berjalan dan **dikelompokkan per bulan**, dengan satu kelompok yang dapat dilipat per bulan (November, Oktober, dan seterusnya) dan hitungan pada masing-masing. Group By juga menawarkan Karyawan, Tahun, dan lainnya. Setiap baris memiliki empat tombol: **Validate Hours**, **Validate OT Hours**, **Edit**, dan **Delete**.

- **Worked Hours**: jam dari kehadiran tervalidasi, dihitung **hingga jam minimum setiap hari** (lembur tidak termasuk, dan hari cuti yang disetujui tidak dihitung).
- **Pending Hours**: jam minimum yang masih belum dikerjakan.
- **Overtime Hours**: hanya lembur yang disetujui.
- **Hours to Validate**: jam dari kehadiran yang belum divalidasi.
- **Not Approved OT Hours**: lembur dari hari tervalidasi yang belum disetujui.

Tidak ada yang menghitung ulang per bulan. Setiap perubahan kehadiran hanya menambahkan selisihnya ke baris bulan tempat kehadiran itu berada, sehingga mengedit kehadiran lama memperbarui bulan lama tersebut. **Create**, **Export**, dan **Delete** tersedia bagi pemegang izin dan manajer.
