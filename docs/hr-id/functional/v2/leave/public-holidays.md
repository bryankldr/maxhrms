# **Hari Libur Umum**

**Public Holidays** adalah kalender hari libur perusahaan.

Buka **Leave → Public Holidays**. Ini adalah kalender hari libur perusahaan. Hari libur muncul di panel Upcoming Holidays pada dasbor, dalam absensi, dan dalam perhitungan hari cuti.

![Daftar Hari Libur Umum dengan pencarian, filter, aksi, buat, kolom berulang dan berlaku untuk semua, serta aksi baris](media/holidays-list.png)

1. Pencarian
2. Filter dan Aksi
3. Buat
4. Pilih
5. Kolom Recurring dan Available for All
6. Aksi baris

Kolomnya adalah Holiday Name, Start Date, End Date, Recurring, Available for All, dan Company. Ikon barisnya adalah **Duplicate**, **Edit**, dan **Delete**. **Actions** berisi opsi massal. Centang baris yang Anda inginkan (atau gunakan **Select** untuk memilih semuanya), lalu pilih **Delete** atau **Export** untuk menerapkannya pada semua hari libur yang dicentang sekaligus. **Import** memuat hari libur dari spreadsheet dan tidak memerlukan baris yang dicentang. Import yang gagal menghasilkan laporan yang dapat diunduh berisi baris yang tidak berhasil diproses.

## **Tambahkan hari libur**

![Formulir Buat Hari Libur dengan Available For All dimatikan, menampilkan pemilih departemen, jabatan, dan karyawan](media/holidays-create-form.png)

1. Available For All dimatikan
2. Tiga pemilih yang muncul

- **Holiday Name** — misalnya Natal atau Hari Buruh.
- **Start Date** dan **End Date** — hari-hari yang dicakup libur. Libur satu hari mengulangi tanggal yang sama di keduanya. Tanggal akhir tidak boleh lebih awal dari tanggal mulai.
- **Recurring** — mengulangi hari libur setiap tahun, bukan hanya sekali.
- **Available For All (1)** — aktif secara default, artinya hari libur berlaku untuk semua orang. Matikan untuk memilih siapa saja yang disertakan.
- **Department**, **Job Position**, dan **Employees (2)** — hanya muncul ketika Available For All nonaktif. Anda harus memilih setidaknya satu. Ketiganya digabungkan, sehingga hari libur menjangkau semua orang yang cocok dengan salah satunya. Untuk hari libur yang milik satu perusahaan, pencocokan departemen dan jabatan dibatasi pada karyawan perusahaan tersebut.
- **Company** — membatasi hari libur ke satu perusahaan. Pilih *All Companies* untuk hari libur yang berlaku di mana saja.

Orang-orang yang dijangkau hari libur terbatas dihitung saat Anda menyimpannya, dan hanya karyawan aktif yang dihitung. Jika seseorang bergabung dengan departemen kemudian, edit dan simpan kembali hari libur tersebut.

![Detail hari libur yang dibatasi untuk dua departemen dan dua jabatan, beserta karyawan yang dijangkaunya](media/holidays-detail.png)

1. Hari libur
2. Kolom-kolom
3. Departemen, jabatan, dan karyawan yang dijangkau
4. Duplicate, Edit, dan Delete

Gunakan **Duplicate** untuk membuat hari libur serupa pada tanggal lain.

## **Apa yang dipengaruhi hari libur**

- **Permohonan cuti.** Untuk jenis cuti yang diatur ke **Exclude Holidays**, tanggal hari libur yang berlaku bagi karyawan tidak dipotong. Hari libur yang dibatasi untuk orang lain tidak dihitung untuk mereka.
- **Absensi.** Pada hari libur, jam kerja minimum turun ke nol dan absensi libur dilacak terpisah.
- **Cuti kompensasi.** Orang yang bekerja pada hari libur dapat mengajukan permohonan kompensasi.
- **Dasbor.** Hanya hari libur yang tersedia untuk semua yang muncul di panel tingkat perusahaan.
