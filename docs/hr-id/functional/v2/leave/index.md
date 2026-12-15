# **Cuti**

Modul Cuti menentukan siapa yang dapat cuti, berapa lama, dan dengan gaji berapa. Modul ini menyimpan saldo cuti setiap orang, menerima permohonannya, mengirimnya ke penyetuju yang tepat, dan menyimpan catatan setiap hari yang ditambahkan atau diambil. Absensi dan Payroll membacanya, sehingga cuti yang disetujui juga muncul di sana. Buka dari **Leave** di sidebar.

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0. Tangkapan layar berasal dari perusahaan demo, "Lakeside Works Inc.", dengan 35 karyawan. Kami menambahkan catatan sampel di mana tampilan detail perlu menunjukkan setiap opsi, misalnya jenis Executive Leave. Di mana sesuatu dibaca dari kode produk tetapi tidak dijalankan, teks menyatakannya.
:::

## **Apa yang baru di 2.4.0**

Jika Anda menggunakan versi lama atau panduan cuti versi lama, inilah perubahan yang akan Anda perhatikan pertama kali.

- **Buku Besar Cuti** menjelaskan setiap saldo. Mencantumkan dari mana setiap hari berasal, ke mana hari itu pergi, dan apa yang akan datang.
- **Cuti prediktif.** Permohonan dinilai terhadap saldo pada hari cuti **berakhir**, sehingga seseorang dapat memesan cuti Januari pada bulan Desember, sebelum saldo direset.
- **Reset yang terlewat dapat dikejar.** Reset yang tidak berjalan menunjukkan titik merah, dan HR dapat menjalankannya untuk satu orang atau seluruh jenis cuti.
- **Membatalkan cuti yang disetujui adalah permohonan.** Karyawan meminta, manajer menyetujui atau menolak, dan cuti tetap berlaku sampai saat itu.
- **Jenis cuti memiliki formulir dua langkah** dengan persentase gaji kustom, akumulasi yang kedaluwarsa, dan syarat kelayakan.
- **Satu dasbor untuk HR.** Dasbor cuti karyawan sudah tidak ada. Karyawan mulai dari **Permohonan Cuti Saya**.
- **Alokasi, cuti kompensasi, hari libur mingguan, dan aturan cuti** kini memiliki bagian tersendiri di sini.
- **Benturan cuti dan sanksi** tampil pada daftar permohonan, dan persetujuan multi-langkah menampilkan kemajuannya.

## **Bagaimana modul ini tersusun**

Buka **Leave** di sidebar. Submenunya adalah:

| Submenu | Untuk apa | Siapa yang melihatnya |
|---|---|---|
| Dashboard | Permohonan menunggu, siapa yang cuti, dan grafik penggunaan | Orang dengan izin *view leave request* |
| My Leave Requests | Saldo Anda, permohonan Anda, dan formulir Pengajuan | Semua orang |
| Compensatory Leave Requests | Klaim cuti untuk pekerjaan yang dilakukan pada hari libur | Saat cuti kompensasi diaktifkan (memerlukan modul Absensi) |
| Leave Requests | Permohonan semua orang, persetujuan, dan pembatalan | Pemegang izin, manajer pelapor, dan penyetuju |
| Leave Allocation Request | Minta hari tambahan pada saldo | Semua orang (tab kedua untuk manajer dan HR) |
| Leave Balances | Saldo setiap karyawan dan buku besar | Izin *view leave balance*, atau manajer pelapor |
| Restricted Leave Periods | Tanggal di mana cuti tidak dapat diajukan | Izin *view restricted leave* |
| Public Holidays | Kalender hari libur perusahaan | Semua orang |
| Weekly Off Days | Hari libur berulang seperti Minggu | Terbuka di **Settings → Organization** |
| Configuration | Jenis cuti dan aturan persetujuan ganda | Izin *view leave type* |

Beberapa istilah digunakan di seluruh modul:

- **Jenis cuti** adalah jenis cuti, seperti Sick Leave atau Annual Leave, dengan aturannya sendiri.
- **Saldo** adalah berapa hari satu karyawan miliki dari satu jenis cuti.
- **Carryforward** berarti hari yang tidak terpakai disimpan untuk periode berikutnya.
- **Reset** berarti saldo kembali ke jatah jenis cuti sesuai jadwal.
- **Reporting manager** adalah manajer karyawan, orang yang menjadi atasan mereka. Permohonan cuti pergi kepada mereka untuk persetujuan kecuali aturan persetujuan menentukan lain.

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [Dasbor Cuti](/hr-id/functional/v2/leave/dashboard) | **Leave → Dashboard** | Angka dan grafik cuti tingkat perusahaan |
| [Permohonan Cuti Saya](/hr-id/functional/v2/leave/my-leave-requests) | **Leave → My Leave Requests** | Saldo dan permohonan Anda sendiri, mengajukan dan membatalkan |
| [Permohonan Cuti](/hr-id/functional/v2/leave/leave-requests) | **Leave → Leave Requests** | Permohonan semua orang, persetujuan, sanksi, dan pembatalan |
| [Cuti prediktif](/hr-id/functional/v2/leave/forecasted-leave) | **Leave → My Leave Requests and Leave Requests** | Memesan cuti terhadap saldo yang belum direset |
| [Saldo Cuti](/hr-id/functional/v2/leave/leave-balances) | **Leave → Leave Balances** | Saldo setiap karyawan, menugaskan jenis cuti |
| [Buku Besar Cuti dan Reset](/hr-id/functional/v2/leave/leave-ledger) | **Leave → Leave Balances → ikon Leave Ledger** | Mengapa saldo menjadi apa adanya, dan bagaimana reset berjalan |
| [Permohonan Alokasi Cuti](/hr-id/functional/v2/leave/leave-allocation-requests) | **Leave → Leave Allocation Request** | Meminta hari tambahan pada saldo |
| [Permohonan Cuti Kompensasi](/hr-id/functional/v2/leave/compensatory-leave-requests) | **Leave → Compensatory Leave Requests** | Mengklaim cuti untuk pekerjaan pada hari libur |
| [Periode Cuti Terbatas](/hr-id/functional/v2/leave/restricted-leave-periods) | **Leave → Restricted Leave Periods** | Memblokir permohonan cuti atas rentang tanggal |
| [Hari Libur Umum](/hr-id/functional/v2/leave/public-holidays) | **Leave → Public Holidays** | Kalender hari libur perusahaan |
| [Konfigurasi Cuti](/hr-id/functional/v2/leave/configuration) | **Leave → Configuration** | Jenis cuti dan aturan persetujuan ganda |
| [Aturan Cuti](/hr-id/functional/v2/leave/leave-rules) | **Settings → Leave → Leave Rules** | Cuti kompensasi dan permohonan tanggal lampau |
| [Hari Libur Mingguan](/hr-id/functional/v2/leave/weekly-off-days) | **Settings → Organization → Weekly Off Days** | Hari libur berulang seperti setiap Minggu |
| [Pertanyaan yang Sering Diajukan](/hr-id/functional/v2/leave/faq) | | Jawaban singkat untuk pertanyaan cuti umum |

## **Siapkan sebelum Anda mulai**

- Jenis cuti, di [Konfigurasi](/hr-id/functional/v2/leave/configuration).
- Hari libur mingguan, di **Settings → Organization → Weekly Off Days**. Lihat [Hari Libur Mingguan](/hr-id/functional/v2/leave/weekly-off-days).
- Karyawan dan manajer pelapor mereka, dari [Karyawan](/hr-id/functional/v2/employee).

## **Tugas umum**

- [Setujui permohonan cuti](/hr-id/functional/v2/leave/guides/approve-a-leave-request)
- [Buat permohonan cuti untuk karyawan](/hr-id/functional/v2/leave/guides/create-a-leave-request-for-an-employee)
- [Siapkan jenis cuti dan akumulasi](/hr-id/functional/v2/leave/guides/set-up-leave-types-and-carry-forward)
- [Tugaskan cuti kepada karyawan](/hr-id/functional/v2/leave/guides/assign-leave-to-employees)

## **Artikel bantuan**

- [Mengapa permohonan cuti menghitung akhir pekan sebagai hari cuti?](/hr-id/functional/v2/leave/help/why-does-a-leave-request-count-the-weekend-as-leave-days)
- [Mengapa karyawan dapat meminta hari cuti lebih banyak daripada saldo?](/hr-id/functional/v2/leave/help/why-can-an-employee-request-more-leave-days-than-the-balance)

## **Hal yang terjadi secara otomatis**

- **Reset dan kedaluwarsa.** Pekerjaan latar belakang berjalan setiap empat jam dan menerapkan reset serta kedaluwarsa akumulasi setiap saldo saat jatuh tempo.
- **Notifikasi.** Karyawan diberi tahu ketika saldo ditugaskan atau diedit dan ketika permohonan alokasi atau kompensasi diputuskan. Penyetuju diberi tahu ketika permohonan membutuhkan mereka, termasuk langkah berikutnya dalam rantai.
- **Email.** Persetujuan, penolakan, dan keputusan pembatalan juga dikirim lewat email.
- **Persetujuan otomatis.** Jenis cuti yang tidak memerlukan persetujuan disetujui dan dipotong seketika permohonan disimpan.
- **Absensi.** Cuti yang disetujui tampil dalam absensi. Cuti dengan pembatalan tertunda tetap dihitung sebagai cuti di sana.

Pekerjaan reset memerlukan proses penjadwal MAX HRMS berjalan.

## **Siapa dapat melakukan apa**

Sebagian besar aksi diizinkan baik oleh izin maupun dengan menjadi manajer yang tepat.

| Aksi | Memerlukan |
|---|---|
| Melihat Dasbor Cuti | *View leave request* |
| Mengajukan cuti sendiri, meminta pembatalan | Semua orang |
| Melihat dan bertindak atas permohonan orang lain | *View leave request*, atau menjadi manajer pelapor atau penyetuju mereka |
| Menyetujui, menolak, menyetujui massal atau menolak | *Change leave request*, atau menjadi manajer atau penyetuju. Tidak pernah permohonan sendiri kecuali Anda superuser. |
| Menambah permohonan untuk orang lain | *Add leave request*, atau menjadi manajer mereka |
| Mencatat sanksi | Menjadi manajer, atau *change penalty accounts* |
| Melihat Saldo Cuti | *View leave balance*, atau menjadi manajer pelapor |
| Menugaskan, mengimpor, atau membuat saldo | *Add leave balance* |
| Mengedit saldo, menjalankan reset yang terlewat untuk satu orang | *Change leave balance* |
| Menjalankan reset yang terlewat untuk jenis cuti | *Change leave type* |
| Membuat, mengedit, atau menghapus jenis cuti dan aturan persetujuan | Izin tambah, ubah, atau hapus yang sesuai |
| Periode Cuti Terbatas | *View restricted leave* untuk melihat, *add* untuk mengubah |
| Aturan Cuti | *Add restricted leave*, atau *view attendance validation condition* |
| Permohonan Cuti Kompensasi | Absensi terinstal dan saklar aktif |

::: info Dilihat saat pengujian
Hal berikut diperiksa sebelumnya dengan empat pengguna sampel: Maya Chen (administrator), Daniel Okafor (HR Manager), Sofia Rossi (manajer teknik, tanpa izin tambahan), dan Ravi Menon (pengembang).

- Manajer pelapor tanpa *view leave request* tetap mendapatkan **Leave Requests** dan hanya melihat timnya (Sofia melihat tiga dari lima permohonan; Maya dan Daniel melihat kelimanya).
- Ravi tidak memiliki item **Leave Requests**. Membuka alamatnya mengarahkannya ke **My Dashboard**.
- Sofia dan Ravi tidak memiliki item **Dashboard** di bawah **Leave**. Sofia yang membuka `/leave/dashboard/` secara diam-diam mendarat di Dashboard utama.
- Sofia dan Ravi melihat "You Don't Have Permission" jika mereka membuka **Configuration** melalui alamat.
:::
