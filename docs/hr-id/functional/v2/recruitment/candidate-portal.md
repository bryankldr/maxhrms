# **Portal Kandidat**

**Portal Kandidat** memungkinkan kandidat masuk dan mengikuti lamaran mereka sendiri. Anda mengaktifkannya di Pengaturan, lalu memberikan akses kepada setiap kandidat.

Portal kandidat memungkinkan pelamar memeriksa status mereka, melihat wawancara, mengunggah dokumen yang diminta, dan membaca catatan yang Anda pilih untuk dibagikan.

## **Mengaktifkannya**

Buka **Pengaturan → Rekrutmen → Portal Kandidat**.

![Pengaturan Portal Kandidat dengan dua sakelar dan masa percobaan bawaan](media/settings-candidate-portal.png)

1. Pelacakan Lamaran
2. Visibilitas Penilaian
3. Masa percobaan bawaan dalam hari

- **Pelacakan Lamaran** mengaktifkan pintasan sisi HR untuk portal, seperti *Permintaan Dokumen* pada kartu dan *Buat permintaan dokumen* di menu Kandidat.
- **Visibilitas Penilaian** (dieja seperti itu dalam produk) menampilkan penilaian bintang keseluruhan kandidat pada halaman pelacakan mereka.
- **Masa Percobaan Bawaan (Hari)** adalah 90 kecuali Anda mengubahnya. Ketika kandidat mendapat tanggal bergabung, tanggal berakhir masa percobaan diisi darinya. Mengubah angka memperbarui tanggal berakhir masa percobaan kandidat yang sudah memiliki tanggal bergabung.

Dalam pengujian sebelumnya, login kandidat berfungsi ketika kedua sakelar nonaktif, sehingga sakelar mengontrol apa yang dilihat staf dan apakah penilaian muncul, bukan apakah login berfungsi.

## **Memberi akses kandidat**

Klik **Kirim Undangan** (ikon kunci) pada sebuah baris. MAX HRMS meminta Anda mengonfirmasi.

![Konfirmasi untuk mengirim email kata sandi login pelacakan baru kepada kandidat](media/candidates-send-invitation-confirm.png)

1. Konfirmasinya
2. Konfirmasi

Kandidat menerima email dengan tautan login, email mereka, dan kata sandi sepuluh karakter. Mengirim lagi membuat kata sandi baru dan yang lama berhenti berfungsi. Kata sandi hanya diubah setelah email terkirim. MAX HRMS hanya menyimpan versi tersandi, sehingga Anda tidak dapat membacanya kembali.

## **Apa yang dilihat kandidat**

Kandidat membuka halaman login, mengetik email dan kata sandi dari undangan, lalu mengklik **Tampilkan Hasil**.

![Halaman login Pelacakan Lamaran dengan email, kata sandi, dan Tampilkan Hasil](media/candidate-portal-login.png)

1. Email
2. Kata sandi
3. Tampilkan Hasil

Halaman pelacakan di bawah adalah yang dilihat staf dengan *Lihat pelacakan diri kandidat*; kandidat melihat halaman yang sama setelah masuk.

![Halaman pelacakan kandidat dengan progres, wawancara, dokumen, dan catatan](media/candidate-portal-tracking.png)

1. Hitungan ringkasan
2. Pesan status
3. Progres lamaran
4. Wawancara
5. Dokumen
6. Catatan

- Bagian atas menampilkan posisi pekerjaan dan lowongan, jumlah wawancara, dokumen tertunda, dan seberapa jauh kandidat melangkah.
- Baris status berbunyi "Lamaran Anda sedang ditinjau", atau memberi selamat kepada kandidat terpilih, atau menyatakan kandidat tidak terpilih.
- **Progres Lamaran** menampilkan tahap-tahap dengan tanda centang untuk setiap tahap yang dilalui. Tahap Rejected tidak ditampilkan.
- **Wawancara** dapat difilter menurut Semua, Mendatang, Selesai, dan Kedaluwarsa.
- **Dokumen** mencantumkan permintaan dan memungkinkan kandidat mengunggah berkas.
- **Catatan** menampilkan catatan yang Anda tandai terlihat oleh kandidat, dan kandidat dapat menambahkan catatan sendiri. Tim Anda diberi tahu ketika mereka melakukannya.

Staf dapat melihat halaman yang sama dengan *Lihat pelacakan diri kandidat*.

## **Aturan keamanan**

- Setelah **5 kata sandi salah untuk satu email** atau **20 untuk satu alamat jaringan** dalam 15 menit, login berhenti menerima percobaan untuk sementara.

![Halaman login yang menampilkan pesan terlalu banyak percobaan](media/candidate-portal-too-many-attempts.png)

1. Pesaannya

*"Terlalu banyak percobaan. Harap coba lagi dalam beberapa menit." (salinan uji sebelumnya).*

- Jika kandidat **diarsipkan**, atau lowongannya **ditutup atau diarsipkan**, login menolak mereka. Akses kembali ketika Anda meng-un-arsipkan kandidat atau membuka kembali lowongan.

![Halaman login yang menampilkan pesan akses dinonaktifkan](media/candidate-portal-access-disabled.png)

1. Pesaannya

*"Akses Anda ke pelacakan lamaran telah dinonaktifkan. Silakan hubungi perekrut." (salinan uji sebelumnya).*
