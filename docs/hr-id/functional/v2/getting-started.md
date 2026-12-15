# **Memulai**

Halaman ini mencakup masuk, menjelajahi antarmuka, dan kontrol di bilah atas. Semuanya sama di setiap halaman MAX HRMS.

::: info Tentang halaman ini
Ditulis untuk MAX HRMS 2.4.0. Tangkapan layar diambil di perusahaan demo, "Lakeside Works Inc.", masuk sebagai administrator. Jika sesuatu dibaca dari kode produk dan tidak dijalankan, teksnya menyebutkan hal itu.
:::

## **Masuk**

Buka alamat MAX HRMS Anda di browser.

![Halaman masuk](getting-started/media/sign-in.png)

1. **Username**: nama masuk Anda.
2. **Password**: ikon mata di ujung kanan menampilkan atau menyembunyikan apa yang Anda ketik.
3. **Forgot Password ?** memulai reset kata sandi.
4. **Sign In** mengidentifikasi Anda.

Setelah masuk berhasil, Anda mendarat di [Dashboard](/hr-id/functional/v2/dashboard).

::: info Penamaan pada kode terbaru
Pada sumber 2 Desember 2026, tombol masuk berlabel **Secure Sign-in**, dan tautan **Forgot password?** disembunyikan pada instalasi baru yang masih dalam penyiapan. Ini dibaca dari sumber; kami tidak menjalankannya.
:::

## **Sidebar**

Sidebar di sebelah kiri adalah cara utama berpindah-pindah. Sidebar mencantumkan satu entri per modul:

**Dashboard, Employee, Attendance, Leave, Payroll, Recruitment, Onboarding, Offboarding, Surveys, Performance, Project, Assets, Tickets, Reports.**

Klik modul untuk membuka halamannya, misalnya **Leave** membuka **Dashboard, My Leave Requests, Leave Requests**, dan seterusnya. Halaman mana yang muncul tergantung pada izin Anda.

Di bagian atas sidebar, ikon gembok menyematkan sidebar tetap terbuka atau membiarkannya runtuh saat penunjuk meninggalkannya. Bagian bawah sidebar menampilkan versi MAX HRMS (**Version 2.4.0** pada demo), yang berguna untuk dikutip saat menghubungi dukungan.

## **Bilah atas**

![Kontrol bilah atas bernomor](getting-started/media/top-bar.png)

| # | Kontrol | Fungsi |
|---|---|---|
| 1 | Jam check-in | Mencatat check-in Anda untuk kehadiran. Di sini terbaca **00:00:00** karena belum ada yang check-in. Kehadiran dibahas dalam bab tersendiri. |
| 2 | Ikon bulan / terang | Beralih antara tampilan terang dan gelap. Pilihan Anda diingat. |
| 3 | Roda gigi | Membuka **Settings**, dimulai dari **System Preferences**. |
| 4 | Ikon bantuan (**Take a tour**) | Membuka **Product Tours**. |
| 5 | Bel | Membuka notifikasi Anda. Angka merah adalah jumlah yang belum Anda baca. |
| 6 | Ikon gedung | Berpindah perusahaan. |
| 7 | Nama Anda | Membuka menu profil. |

### **Take a tour**

![Panel product tours](getting-started/media/product-tours.png)

1. Daftar **Product Tours**. Demo menampilkan tiga tur: **Getting Started**, **Welcome to Lakeside HR**, dan **Dashboard Highlights**. Klik tur untuk memulainya. **Welcome to Lakeside HR** adalah tur khusus yang ditambahkan ke demo; tur dikelola di [Product Tours](/hr-id/functional/v2/settings/product-tours) pada Settings.

Tur yang terbuka dapat ditutup dengan **Esc**.

::: tip Kunjungan pertama
Saat pertama kali membuka dashboard, MAX HRMS mungkin menampilkan tur **Welcome** singkat. Tekan **Esc** untuk menutupnya. Anda dapat membukanya lagi kapan saja dari ikon bantuan.
:::

### **Notifikasi**

![Panel notifikasi](getting-started/media/notifications.png)

1. Panel **Notifications** mencantumkan notifikasi Anda, terbaru lebih dulu. Setiap notifikasi menampilkan pesan, berapa lama lalu tiba, dan siapa pengirimnya. Panel dapat digulir, dan tautan **View all Notification** di bagian bawah membuka daftar lengkap.
2. Tiga ikon di atas: **Notification Sound**, **Mark All as Read**, dan **Clear Notifications** (nama dibaca dari kode produk; kami tidak mengkliknya, karena keduanya mengubah apa yang dilihat pengguna demo).
3. Satu notifikasi, di sini pengingat tugas dari modul Onboarding.

### **Berpindah perusahaan**

![Pengalih perusahaan](getting-started/media/company-switcher.png)

1. Daftar perusahaan. Satu instalasi MAX HRMS dapat menampung beberapa perusahaan. Pada demo perusahaan-perusahaan tersebut adalah **All Company** dan **Lakeside Works Inc.**; tanda centang menandai perusahaan tempat Anda bekerja. Dashboard mengulangi pilihan tersebut sebagai **Company: Lakeside Works Inc.** di bawah judul halaman.

### **Menu profil Anda**

![Menu profil](getting-started/media/profile-menu.png)

1. Nama dan foto Anda. Klik untuk membuka menu. Titik di samping foto adalah status check-in Anda.
2. Menunya:
   - **My Profile** membuka catatan karyawan Anda sendiri.
   - **Change Username** dan **Change Password** untuk mengubah detail masuk Anda.
   - **Logout** mengakhiri sesi Anda.

## **My views dan organization views**

Banyak modul memiliki dua jenis halaman. Halaman bernama **My ...** (misalnya **My Attendances** dan **My Leave Requests**) menampilkan catatan Anda sendiri. Halaman lainnya (misalnya **Attendances** dan **Leave Requests**) untuk bekerja dengan catatan orang lain, sehingga itulah yang digunakan administrator atau manajer.
