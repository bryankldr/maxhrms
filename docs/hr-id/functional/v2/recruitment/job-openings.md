# **Lowongan Kerja**

**Lowongan Kerja** adalah tempat Anda membuat dan mengelola rekrutmen.

Buka **Rekrutmen → Lowongan Kerja**. Daftar ini menampilkan setiap lowongan; yang ditutup dan diarsipkan disembunyikan sampai Anda mengubah filternya.

![Daftar lowongan kerja dengan pencarian, filter, buat, kolom lowongan, dan aksi baris](media/jobs-list.png)

1. Pencarian, Filter, dan Buat
2. Kolom Lowongan (Vaccancy) dan Total Rekrut
3. Aksi baris
4. Legenda warna Terbuka / Ditutup

Kolomnya adalah Rekrutmen, Manajer, Posisi Terbuka, Lowongan (Vaccancy), Total Rekrut, Tanggal Mulai, Tanggal Berakhir, dan Status. **Total Rekrut** terbaca seperti "1 Terpilih dari 13 Kandidat". Bagan ini menghitung kandidat yang berada di tahap Terpilih. Label "Vaccancy" dieja seperti itu dalam produk. Klik baris untuk melihat detailnya dalam popup.

Ikon pada kolom **Aksi** adalah, dari kiri ke kanan:

| Ikon | Fungsinya |
|---|---|
| Share Link | Menyalin tautan lamaran publik untuk lowongan ini dan menampilkan "Tautan disalin". Gunakan di situs web atau dalam pesan Anda. |
| Duplikat | Membuka wizard yang sudah terisi dengan detail yang sama sehingga Anda dapat menyesuaikan dan menyimpan salinannya. |
| Arsipkan | Menyembunyikan lowongan tanpa menghapusnya. Kandidat dan riwayat tetap ada. |
| Tutup | Menandai lowongan sebagai ditutup. Lowongan yang ditutup keluar dari halaman karier dan pipeline. |
| Edit | Membuka wizard tiga langkah yang sama. |
| Hapus | Menghapus lowongan. MAX HRMS menolak jika ada kandidat terlampir; arsipkan saja. |

Penyaringan bekerja seperti di mana-mana dalam MAX HRMS. Panel filter menawarkan Rekrutmen, Manajer, Perusahaan, Ditutup, Diterbitkan, Tanggal Mulai Dari, Sampai Tanggal Berakhir, dan Aktif, serta opsi **Lanjutan** untuk kondisi Anda sendiri.

## **Membuat lowongan**

Klik **Buat**. Jendela *Tambah Rekrutmen* memiliki tiga langkah dan tidak ada yang disimpan sampai langkah terakhir.

**Langkah 1: Rekrutmen.**

![Langkah 1 Tambah Rekrutmen dengan judul, deskripsi, manajer, tanggal, template survei, keterampilan, dan sakelar](media/wizard-step1.png)

1. Judul
2. Deskripsi
3. Manajer
4. Tanggal Mulai
5. Tanggal Berakhir
6. Template Survei
7. Keterampilan
8. Tiga sakelar
9. Lanjut

| Kolom | Catatan |
|---|---|
| Judul | Wajib. Hingga 50 karakter. |
| Deskripsi | Wajib. Editor teks kaya. Inilah yang dibaca pelamar di halaman karier. |
| Manajer | Wajib. Manajer rekrutmen untuk lowongan ini. |
| Tanggal Mulai / Tanggal Berakhir | Tanggal mulai wajib dan bawaan hari ini. Tanggal berakhir tidak boleh sebelum tanggal mulai. |
| Template Survei | Opsional. Pilih satu atau lebih template; pelamar menjawabnya setelah melamar. |
| Keterampilan | Opsional. Digunakan untuk merangking resume dalam Shortlisting Resume. Anda dapat membuat keterampilan baru dari sini. |
| Terbitkan | Aktif secara bawaan. Lowongan yang diterbitkan dan belum ditutup atau diarsipkan muncul di halaman karier. Penerbitan memerlukan total lowongan di atas nol. |
| Gambar Profil Opsional? / Resume Opsional? | Nonaktif secara bawaan, yang menjadikannya wajib pada formulir lamaran. Aktifkan untuk recruitment walk-in atau peran di mana CV tidak diharapkan. |

Jika integrasi LinkedIn aktif, dua kolom lagi muncul: **Posting ke LinkedIn** dan **Akun LinkedIn** yang akan digunakan (lihat [Konfigurasi dan pengaturan](/hr-id/functional/v2/recruitment/configuration)).

**Langkah 2: Lowongan.** Tambahkan satu baris untuk setiap posisi pekerjaan yang Anda rekrut dan masukkan berapa banyak orang yang Anda butuhkan.

![Langkah Lowongan dengan dua baris posisi pekerjaan, total, dan tooltip headcount](media/wizard-step2-vacancy.png)

1. Posisi pekerjaan
2. Lowongan
3. Tambah Baris
4. Total Lowongan
5. Lanjut

*Arahkan kursor ke kotak lowongan untuk melihat tooltip headcount.*

- Satu posisi pekerjaan hanya dapat muncul pada satu baris, dan Anda memerlukan setidaknya satu baris.
- Biarkan lowongan kosong dan akan tampil "Tidak Ditentukan" dan menambah nol.
- Total semua baris menjadi jumlah lowongan lowongan tersebut.
- Tabel juga menampilkan **Total Dilamar** dan **Terpilih** untuk setiap posisi, yang menjadi berguna saat Anda mengedit lowongan yang sedang berjalan.

**Headcount.** Posisi pekerjaan dapat memiliki headcount yang diatur padanya. Jika ada, MAX HRMS tidak akan membiarkan lowongan terbuka melebihi tempat yang masih kosong. Tempat kosong adalah headcount, dikurangi karyawan aktif yang sudah ada di posisi tersebut, dikurangi lowongan pada lowongan terbuka lainnya untuknya. Arahkan kursor ke kotak lowongan untuk melihat hitungannya. Pada salinan uji sebelumnya, di mana suatu posisi memiliki headcount, terbaca *Headcount 28 · Di Posisi 20 · Sudah Terbuka 0 → Tersisa 8*. Posisi tanpa headcount, seperti setiap posisi pada demo, menampilkan *Tidak Ada Headcount: Tanpa Batas*, seperti pada tangkapan layar di bawah.

![Langkah Lowongan yang menampilkan tooltip headcount di samping kotak lowongan](media/wizard-step2-headcount-tooltip.png)

1. Tooltip headcount
2. Di sini untuk posisi tanpa headcount, dan petunjuk di atas tabel

Jika Anda meminta lebih dari tempat yang tersisa, langkah menampilkan error dan Lanjut tidak akan melanjutkan.

![Langkah Lowongan dengan pesan error headcount](media/wizard-step2-headcount-limit.png)

1. Posisi pekerjaan
2. Lowongan yang dimasukkan
3. Teks error: "Lowongan (3) Untuk Backend Engineer Melebihi 0 yang Masih Tersedia. Headcount Dikurangi Orang yang Sudah Ada Di Dalamnya Dan Lowongan yang Sudah Terbuka." (salinan uji sebelumnya, di mana posisi tersebut memiliki headcount).

Posisi tanpa headcount tidak memiliki batas. Headcount diatur pada posisi pekerjaan itu sendiri.

**Langkah 3: Pipeline.** Pilih tahap-tahap yang akan dilalui kandidat.

![Langkah Pipeline yang menampilkan pilihan pipeline bawaan dan daftar tahap](media/wizard-step3-pipeline.png)

1. Pipeline bawaan
2. Pipeline kustom
3. Daftar tahap
4. Tautan untuk membuat pipeline kustom
5. Simpan

- **Pipeline bawaan** memberikan satu tahap untuk setiap jenis tahap: Applied, Initial, Test, Interview, Shortlisted, dan Kandidat Ditolak.
- **Pipeline kustom** memungkinkan Anda membangunnya sendiri.

![Pembuat pipeline kustom dengan pegangan seret, nama tahap, jenis, dan tombol Tambah tahap](media/wizard-step3-custom.png)

1. Pegangan seret
2. Nama tahap
3. Jenis tahap
4. Tombol hapus
5. Tambah tahap
6. Atur ulang ke bawaan
7. Simpan

Seret tahap dengan pegangan untuk mengubah urutannya, ganti nama, ubah jenisnya, atau hapus. Aturan berikut berlaku:

- Setiap tahap memerlukan nama, hingga 50 karakter, dan nama tidak boleh berulang.
- Gunakan maksimal 30 tahap.
- **Applied, Shortlisted, dan Rejected masing-masing hanya dapat digunakan sekali** dalam pipeline, dan pipeline harus memiliki tahap Applied.
- Tahap yang masih memiliki kandidat tidak dapat dihapus. Pindahkan kandidatnya terlebih dahulu.

Klik **Simpan** untuk membuat lowongan. MAX HRMS membawa Anda ke pipeline-nya.

## **Edit, tutup, arsipkan, dan hapus**

Edit membuka tiga langkah yang sama, dengan pembuat pipeline yang dimulai dari tahap yang sudah Anda miliki. Gunakan untuk mengganti nama tahap, mengubah urutannya, atau menambah yang baru. **Tutup** dan **Arsipkan** dapat dibatalkan (ikonnya berubah menjadi *Buka Kembali* atau *Un-archive*). **Hapus** tidak dapat dibatalkan.
