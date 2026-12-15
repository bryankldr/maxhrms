# **Dashboard**

Item pertama di sidebar adalah **Dashboard**, dan halaman inilah yang Anda datangi setelah masuk. Apa yang Anda lihat tergantung pada siapa Anda. Manajer, HR, dan administrator mendapatkan **dashboard analitik** dengan angka dan grafik perusahaan. Semua orang lain diarahkan ke **My Dashboard**, halaman pribadi dengan kehadiran, permintaan cuti, dan target mereka sendiri.

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0. Tangkapan layar berasal dari perusahaan demo, "Lakeside Works Inc.", dengan 35 karyawan. Kami masuk sebagai administrator, manajer atasan, pengguna HR, dan karyawan biasa untuk melihat setiap tampilan. Beberapa pernyataan pertama diuji pada salinan uji sebelumnya dengan 173 karyawan, dan teksnya menyebutkan hal itu jika relevan. Jika sesuatu dibaca dari kode produk dan tidak dijalankan, teksnya menyebutkan hal tersebut. Demo berisi data contoh biasa, sehingga beberapa kartu terlihat sepi: belum ada yang check-in pada hari tangkapan layar, sehingga Checked In Today terbaca 0. Kami menampilkan apa yang benar-benar ada di layar.
:::

## **Apa yang baru di 2.4.0**

Jika Anda menggunakan versi lama, berikut perubahan yang akan Anda perhatikan lebih dulu.

- **Kumpulan grafik baru.** Grafik lama (Attendance Overview by overtime, Attendance Trend, Leave Coverage, Employee Status, dan Payroll Summary) dihapus. Halaman kini memiliki sepuluh grafik, dicantumkan di [Grafik](/hr-id/functional/v2/dashboard/charts).
- **Kartu KPI baru:** Total Employees, Checked In Today, Not Checked In Today, dan On Leave. Kartu Open Recruitments lama dihapus.
- **Tombol periode** (Today, This Week, Last Week, This Month, Last Month, This Year) dan rentang tanggal khusus di bagian atas halaman.
- **Checklist penyiapan** untuk instalasi baru.
- **Tiga panel samping:** Announcements, Birthdays & Anniversaries, dan Pending Approvals.
- **Tombol beralih.** **My Dashboard** pada dashboard utama dan **Admin Dashboard** pada My Dashboard membawa Anda dari satu ke yang lain.
- **My Dashboard dibangun ulang.** Kini ia memiliki empat kartu, kalender kehadiran bulanan, dan panel sampingnya sendiri. Pemilih bulannya tidak lagi tersembunyi.

## **Dashboard mana yang Anda lihat**

MAX HRMS memilih salah satu dari empat tampilan untuk Anda setiap kali Anda membuka Dashboard. Aturan pertama yang cocok menang.

| Anda adalah | Anda mendapatkan |
|---|---|
| Superuser atau pengguna staff | Dashboard analitik, dengan setiap grafik yang diizinkan izin Anda |
| Seseorang dengan izin *view employee*, *view leave request*, dan *view recruitment* | Tampilan sama seperti superuser |
| Seseorang dengan *view employee* dan *view leave request* (HR) | Dashboard analitik. Grafik rekrutmen juga memerlukan *view recruitment* |
| Manajer atasan (atasan siapa pun) | Dashboard analitik, dengan angka tim Anda pada kartu |
| Semua orang lain | My Dashboard |

Orang yang hanya memiliki izin rekrutmen mendarat di My Dashboard. Akses rekrutmen saja tidak membuka halaman analitik.

Jika Anda mendarat di yang salah, gunakan tombol beralih di kanan atas. Jika Anda diarahkan ke My Dashboard dan membuka `/dashboard/` sendiri, MAX HRMS mengembalikan Anda ke My Dashboard; satu-satunya jalan masuk adalah menambahkan `?view=analytics` ke alamat (dibaca dari kode produk; kami tidak menjalankannya). Staff dan superuser dapat melihat pratinjau tampilan lain dengan menambahkan `?home_role=manager`, `hr`, atau `leadership` ke alamat (dibaca dari kode produk; kami tidak menjalankannya).

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [Main Dashboard](/hr-id/functional/v2/dashboard/main-dashboard) | **Dashboard** | Header, checklist penyiapan, tombol periode, dan empat kartu KPI |
| [Charts](/hr-id/functional/v2/dashboard/charts) | **Dashboard** | Setiap grafik, apa yang dihitungnya, dan apa yang dibutuhkannya |
| [Side Panels](/hr-id/functional/v2/dashboard/side-panels) | **Dashboard** | Announcements, Birthdays & Anniversaries, dan Pending Approvals |
| [Customize Your Dashboard](/hr-id/functional/v2/dashboard/customize) | **Dashboard → Customize** | Menampilkan, menyembunyikan, dan mengurutkan ulang grafik |
| [Manager and HR Views](/hr-id/functional/v2/dashboard/manager-hr-view) | **Dashboard** | Apa yang dilihat manajer atasan dan pengguna HR |
| [My Dashboard](/hr-id/functional/v2/dashboard/my-dashboard) | **Dashboard → My Dashboard** | Halaman pribadi untuk setiap karyawan |
| [Frequently Asked Questions](/hr-id/functional/v2/dashboard/faq) | | Jawaban singkat untuk pertanyaan umum tentang dashboard |

## **Siapa dapat melakukan apa**

| Aksi | Kebutuhan |
|---|---|
| Membuka dashboard analitik | Superuser atau staff; atau *view employee* dengan *view leave request*; atau menjadi manajer atasan |
| Membuka My Dashboard | Akun pengguna yang terhubung dengan catatan karyawan |
| Melihat checklist penyiapan | Superuser, staff, atau izin untuk menambah departemen atau perusahaan |
| Melihat grafik cuti | *View leave request* |
| Melihat Hire vs Turnover | *View employee* |
| Melihat grafik rekrutmen | *View recruitment* |
| Melihat Attendance Daily Overview | *View attendance*, atau menjadi manajer atasan |
| Melihat grafik tiket | *View ticket* |
| Melihat Pending Approvals | Izin persetujuan apa pun, atau menjadi manajer atasan |
| Menambah pengumuman dari panel | *Add announcement* |
| Menyesuaikan tata letak | Siapa pun yang dapat membuka dashboard analitik |

Tidak ada izin terpisah untuk dashboard itu sendiri. Apa yang Anda lihat ditentukan oleh peran dan izin yang Anda pegang.
