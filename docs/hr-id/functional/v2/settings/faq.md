# **Frequently Asked Questions**

Jawaban singkat untuk pertanyaan yang sering muncul tentang Settings.

## **Mengapa saya tidak melihat ikon roda gigi?**
Roda gigi hanya muncul untuk orang yang memegang setidaknya satu izin pengaturan. Minta administrator memberikan peran yang sesuai dengan halaman yang Anda butuhkan. Mengetik `/settings/` sendiri membuka halaman Settings kosong dengan hanya kartu versi.

## **Apakah Settings berlaku untuk seluruh perusahaan atau satu perusahaan?**
Banyak nilai disimpan per perusahaan, seperti format tanggal dan waktu, mata uang, awalan, akses ekspor bawaan, dan bahasa yang diaktifkan (dibaca dari kode produk). Restrict Login Account dan Restrict Profile Edit bersifat global. Bilah pemberitahuan di bagian atas halaman memberi tahu perusahaan mana yang sedang Anda ubah.

## **Apa yang sebenarnya dibatasi Menu Access Restrictions?**
Judul halaman menyatakan "Default Accessibility" dan petunjuk pencarian menyatakan ia menyembunyikan item menu. Dalam praktiknya ia membatasi apa yang dilihat karyawan biasa dalam daftar karyawan, halaman profil, beberapa grafik dashboard, dan daftar ulang tahun. Lihat [Menu Access Restrictions](/hr-id/functional/v2/settings/menu-access).

## **Di mana tombol masuk Google dan Microsoft?**
Keduanya hanya muncul setelah Anda mengonfigurasi dan mengaktifkan integrasi tersebut. Halaman login workspace contoh tidak memiliki tombol masuk saat kami memeriksanya dalam keadaan keluar. Lihat [Microsoft Sign-In](/hr-id/functional/v2/settings/sign-in-ldap#microsoft-sign-in) dan [Google Sign-In](/hr-id/functional/v2/settings/sign-in-ldap#google-sign-in).

## **Bisakah saya mencadangkan ke Google Drive dari 2.4.0?**
Kami tidak dapat membuatnya selesai. Pekerjaan cadangan membaca pengaturan yang sudah tidak ada dalam model data, dan tidak ada yang mengisi token otorisasi (dibaca dari kode produk). Rencanakan cara lain untuk mencadangkan sampai ini diperbaiki. Lihat [Google Drive Backup](/hr-id/functional/v2/settings/integrations#google-drive-backup).

## **Apakah LDAP mencatatkan staf saya masuk?**
Halaman tersebut membicarakan masuk dan sinkronisasi, tetapi backend sign-in dinonaktifkan pada 2.4.0 (dibaca dari kode produk). Lihat [LDAP](/hr-id/functional/v2/settings/sign-in-ldap#ldap).

## **Apa yang terjadi jika saya menghapus template email?**
Delete adalah tautan, dan penghapusan juga menghapus email automation yang menggunakan template tersebut (dibaca dari kode produk). Periksa daftar automation terlebih dahulu. Lihat [Email Templates](/hr-id/functional/v2/settings/email#email-templates).

## **Saya mengaktifkan pembatasan IP dan sekarang tidak ada yang bisa absen**
Mengaktifkan pembatasan IP dengan daftar kosong memblokir setiap absen dari browser (dibaca dari kode produk). Tambahkan alamat yang diizinkan sebelum Anda mengaktifkannya. Lihat [Attendance Rules](/hr-id/functional/v2/settings/module-rules#attendance-rules).

## **Pengaturan mana yang langsung tersimpan?**
Sakelar dan beberapa formulir tersimpan saat Anda mengkliknya. Peran dan izin tersimpan seketika Anda mencentang kotak, dan mengklik nama peran membuatnya dapat diedit dan tersimpan otomatis. Menu Access Restrictions tersimpan seketika Anda memilih nilai. Anggap setiap kontrol Settings sebagai langsung berlaku.
