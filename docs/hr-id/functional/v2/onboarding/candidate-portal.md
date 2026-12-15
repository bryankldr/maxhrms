# **Portal Kandidat**

**Portal kandidat** adalah wizard singkat yang dibuka karyawan baru dari tautan dalam email undangan mereka. Menyelesaikannya akan membuat catatan karyawan mereka.

## **Empat langkah**

Tautan dalam undangan membuka wizard singkat dengan empat langkah. Tidak perlu login, karena token rahasia dalam tautan mengidentifikasi kandidat. Kami menjalankannya untuk kandidat kedua pada salinan uji lokal, dan enam tangkapan layar portal di bawah berasal dari proses itu.

![Langkah portal 1 Autentikasi dengan kata sandi dan konfirmasi kata sandi](media/portal-step1-login.png)

1. Empat langkah di bagian atas
2. Kata sandi
3. Aturan kata sandi
4. Konfirmasi Kata Sandi
5. Langkah Berikutnya

**Langkah 1: Login.** Kandidat memilih kata sandi. Kata sandi harus minimal 8 karakter, tidak terlalu mirip dengan data pribadi mereka, bukan kata sandi umum, dan bukan angka semua.

![Langkah portal 2 Selamat Datang dengan nama dan email kandidat](media/portal-step2-profile.png)

1. Langkah-langkah
2. Avatar
3. Nama dan email kandidat
4. Langkah Berikutnya

**Langkah 2: Pengaturan Profil.** Layar sambutan menampilkan nama dan email kandidat.

Peringatan dari pengujian kami: pada image Docker, yang menjalankan beberapa proses worker, **Langkah Berikutnya** pada layar ini mengembalikan kami ke langkah 1 dengan pesan "Silakan buat akun Anda terlebih dahulu sebelum melanjutkan pembuatan karyawan", berkali-kali berturut-turut. Akun yang dibuat pada langkah 1 disimpan di memori salah satu worker. Jika kandidat mengalami hal ini, periksa berapa banyak worker yang dijalankan server, dan sampaikan kepada administrator MAX HRMS Anda. Kami berhasil melewatinya dengan membuat akun login terlebih dahulu dari shell server.

![Bagian atas langkah portal 3 dengan nama, telepon, alamat, dan negara](media/portal-step3-personal-top.png)

1. Nama
2. Telepon
3. Alamat
4. Negara, Provinsi, dan Kode Pos

![Bagian bawah langkah portal 3 dengan status pernikahan, kontak darurat, dan Langkah Berikutnya](media/portal-step3-personal-bottom.png)

1. Status pernikahan dan jumlah anak
2. Kontak darurat
3. Langkah Berikutnya

**Langkah 3: Data Pribadi.** Formulir sudah terisi dengan apa yang sudah diketahui MAX HRMS. Kandidat menambahkan yang masih kurang: nama depan dan belakang, telepon (wajib), alamat, negara, provinsi, kode pos, tanggal lahir, jenis kelamin, kualifikasi, pengalaman, status pernikahan, jumlah anak, dan kontak darurat. **Mengirim langkah ini membuat catatan Karyawan** dan mengonfirmasi login kandidat.

![Langkah portal 4 Data Bank dengan bank, alamat, dan kode](media/portal-step4-bank.png)

1. Nama bank dan nomor rekening
2. Cabang dan alamat
3. Negara, provinsi, dan kota
4. Kode bank
5. Selesaikan Onboarding

**Langkah 4: Data Bank.** Kandidat memasukkan nama bank, nomor rekening, cabang, alamat, negara, provinsi, kota, dan kode bank #1 (wajib) dan #2. Klik **Selesaikan Onboarding**.

![Halaman Selamat Datang](media/portal-welcome-aboard.png)

1. Halaman terakhir

*Halaman ini berbunyi "Selamat Datang! Halo, selamat datang di tim kami."*

Wizard berakhir pada halaman **Selamat Datang**. Tautan hanya dapat digunakan satu kali dari awal hingga selesai. Jika kandidat berhenti di tengah, mereka melanjutkan dari tempat terakhir berhenti.

## **Apa yang terjadi setelah portal**

Setelah langkah terakhir:

- Kandidat memiliki catatan **Karyawan**, tertaut pada departemen, posisi pekerjaan, dan perusahaan lowongan, dengan tanggal bergabung yang dibawa, dan login aktif.
- Dokumen yang sudah diunggah dalam Rekrutmen disalin ke karyawan (dibaca dari kode produk).
- Kandidat ditandai sebagai telah dikonversi, dan tugas-tugas mereka muncul pada tab Onboarding karyawan.

**Alokasi membuat placeholder.** Jika Anda membuka **Alokasi** untuk kandidat sebelum mereka menyelesaikan portal, MAX HRMS diam-diam membuat catatan karyawan untuk mereka dengan login dinonaktifkan. Ini berguna untuk menyiapkan cuti dan gaji di awal. Tetapi dalam pengujian kami, kandidat yang sudah memiliki placeholder tidak dapat menyelesaikan portal: langkah 3 menjawab "Karyawan dengan email id sudah ada" lalu menampilkan error *Halaman tidak ditemukan*. Lakukan alokasi setelah kandidat menyelesaikan portal, atau hapus placeholder terlebih dahulu.

Memindahkan kandidat ke tahap akhir mencatat tanggal akhir onboarding mereka (dibaca dari kode produk; kami tidak menjalankannya).
