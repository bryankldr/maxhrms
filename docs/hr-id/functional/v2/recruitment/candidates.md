# **Kandidat**

**Kandidat** mencantumkan semua orang yang telah melamar, dan membuka profil setiap orang.

Buka **Rekrutmen → Kandidat**. Ini adalah setiap kandidat di seluruh lowongan, dengan kandidat aktif ditampilkan secara bawaan.

![Daftar kandidat dengan sakelar, filter, aksi, buat, titik status, dan aksi baris](media/candidates-list.png)

1. Sakelar daftar atau kartu
2. Filter
3. Aksi
4. Buat
5. Titik warna status
6. Ikon aksi baris
7. Nama kandidat

Kolomnya adalah Kandidat, Email, Telepon, Penilaian, Rekrutmen, Posisi Pekerjaan, Tanggal Rekrut, dan Resume. Titik-titik berwarna adalah **Initial, Applied, Test, Interview, Rejected, dan Shortlisted**. Klik salah satunya untuk memfilter berdasarkan jenis tahap tersebut. Setiap baris memiliki strip warna untuk jenis tahapnya. Kolom **Penilaian** menampilkan rata-rata bintang yang diberikan karyawan.

![Kandidat dalam tampilan kartu](media/candidates-card-view.png)

1. Sakelarnya
2. Titik status
3. Kartu kandidat

Arahkan kursor ke ikon di ujung baris untuk melihat namanya: **Resume**, **Konversi Menjadi Karyawan**, **Tambah ke Talent Pool**, **Lihat Pelacakan Diri Kandidat**, **Kirim Undangan**, **Tambah ke Kandidat Ditolak**, **Kirim Email**, **Edit**, dan **Hapus**.

## **Filter dan kelompokkan**

Panel filter sengaja dibuat panjang.

![Panel filter kandidat](media/candidates-filter-panel.png)

1. Temukan filter
2. Grup Kandidat
3. Grup Rekrutmen
4. Terapkan

Anda dapat memfilter berdasarkan telepon, tanggal rekrut, negara, provinsi, jenis kelamin, email, status penolakan, status penawaran, alasan penolakan, rekrutmen, posisi pekerjaan, departemen, perusahaan, manajer rekrutmen, tahap, manajer tahap, jenis tahap, talent pool, dan tanggal. Sejak 2.3.0 Anda juga dapat memfilter berdasarkan **Pertanyaan dan Jawaban** survei. Kelompokkan daftar menurut Rekrutmen, Posisi Pekerjaan, Rekrut, Negara, Tahap, Tanggal bergabung, Akhir masa percobaan, Status Surat Penawaran, Alasan ditolak, Talent pool, atau Departemen.

## **Menu Aksi**

![Menu Aksi kandidat dengan Impor, Ekspor, Surat massal, Buat permintaan dokumen, Arsipkan, Un-archive, dan Hapus](media/candidates-actions-menu.png)

1. Tombol Aksi
2. Menunya

*Impor, Ekspor, Surat massal, Buat permintaan dokumen, Arsipkan, Un-archive, dan Hapus.*

## **Membuat kandidat**

Klik **Buat**. Formulirnya adalah halaman penuh dengan bagian-bagian berkelompok.

![Halaman buat kandidat dengan Identitas Dasar, Kontak dan Alamat, serta Data Pribadi](media/candidates-create-form.png)

1. Foto
2. Identitas Dasar
3. Kontak dan Alamat
4. Data Pribadi
5. Kembali

Identitas Dasar memiliki nama, rekrutmen, posisi pekerjaan, sumber, portofolio, dan resume. Posisi pekerjaan harus salah satu posisi lowongan. Kandidat baru dimulai di tahap Initial lowongan, dan sumbernya adalah "Di dalam software". Resume dan foto wajib kecuali lowongan menyatakan opsional.

## **Mengimpor kandidat**

Pilih **Aksi → Impor**. Ini membuka wizard **Impor Master Data** dengan *Kandidat* sudah dipilih.

![Halaman Impor Master Data yang diatur untuk Kandidat dengan template, area unggah, dan daftar kolom](media/candidates-import-page.png)

1. Data untuk diimpor
2. Unduh Template
3. Area unggah
4. Daftar kolom
5. Aturan untuk berkas ini

1. Klik **Unduh Template** dan isi. Posisi pekerjaan harus sudah ada, dan rekrutmen yang disebut dalam lembar dan belum ada dibuat untuk posisi tersebut.
2. Letakkan berkas CSV atau Excel (hingga 10 MB). Belum ada yang disimpan.
3. Cocokkan kolom Anda dengan milik MAX HRMS, perbaiki yang ditandai, dan konfirmasikan impor.

Jika Anda mengosongkan tahap, MAX HRMS menggunakan tahap awal lowongan.

## **Mengekspor kandidat**

Pilih **Aksi → Ekspor**.

![Jendela Ekspor Kandidat dengan nama berkas, format, pemilih kolom, dan urutan ekspor](media/candidates-export-dialog.png)

1. Nama berkas
2. Format
3. Kolom yang tersedia
4. Daftar urutan ekspor
5. Ekspor

Ketik nama berkas, pilih format, centang kolom, dan seret ke urutan yang Anda inginkan. Jawaban survei dapat diekspor sebagai kolom tambahan. Anda memerlukan izin untuk melihat kandidat dan akses ekspor.

## **Mengirim email**

Gunakan ikon amplop pada baris, atau pilih beberapa baris dan pilih **Aksi → Surat massal**.

![Jendela Kirim Email dengan penerima, subjek, template, isi pesan, dan lampiran](media/candidates-send-mail.png)

1. Kepada dan Juga kirim ke
2. Subjek
3. Template
4. Isi Pesan
5. Lampiran
6. Kirim Email

Pilih template atau tulis pesan dalam editor. Ketik `{` di dalam pesan untuk menyisipkan kolom seperti nama kandidat. Template dapat dilampirkan sebagai PDF, dan Anda dapat menambahkan berkas lain. Email dikirim di latar belakang, dan setiap orang mendapatkan salinan personalisasi masing-masing. Setiap email muncul pada **Mail Log** kandidat.

![Jendela Kirim Email ke Banyak Kandidat](media/candidates-bulk-mail.png)

1. Jendela yang sama untuk beberapa kandidat: orang yang dipilih
2. Subjek
3. Template
4. Isi Pesan
5. Kirim Email

## **Meminta dokumen**

Pilih **Aksi → Buat permintaan dokumen**, atau gunakan *Permintaan Dokumen* pada kartu.

![Jendela Permintaan Dokumen dengan judul, kandidat, format, ukuran maksimum, dan deskripsi](media/candidates-document-request.png)

1. Judul
2. Kandidat
3. Format dan Ukuran Maks dalam MB
4. Deskripsi
5. Simpan

Setiap kandidat mendapat permintaan bernama "Unggah &lt;judul>". Mereka mengunggah berkas di portal kandidat, dan Anda menyetujui atau menolak dengan alasan dari tab **Dokumen** profil mereka. Unggahan diperiksa terhadap format dan ukuran yang Anda atur.

## **Menolak kandidat**

Gunakan *Tambah ke Kandidat Ditolak* pada baris atau kartu.

![Formulir Kandidat Ditolak dengan alasan tolak dan deskripsi](media/candidates-reject-form.png)

1. Alasan tolak
2. Deskripsi
3. Simpan

Anda dapat memilih satu atau lebih alasan (dikelola di [Konfigurasi](/hr-id/functional/v2/recruitment/configuration)). Deskripsi wajib. Menyimpan **memindahkan kandidat ke tahap Rejected** dan menandai mereka ditolak. Untuk membatalkannya, seret kandidat keluar dari tahap Rejected atau gunakan *Hapus Penolakan*, yang mengembalikan mereka ke tahap Applied.

## **Tambah ke talent pool**

![Jendela Tambah ke Talent Pool dengan alasan dan talent pool](media/candidates-add-to-talent-pool.png)

1. Alasan
2. Talent Pool
3. Simpan

Alasan wajib. Kandidat dapat berada di beberapa pool tetapi tidak dua kali dalam pool yang sama. Lihat [Talent Pool](/hr-id/functional/v2/recruitment/talent-pool).

## **Konversi menjadi karyawan**

Klik **Konversi Menjadi Karyawan** pada baris.

![Konfirmasi yang menanyakan apakah kandidat dikonversi menjadi karyawan](media/candidates-convert-confirm.png)

1. Ikon konversi
2. Konfirmasinya
3. Konfirmasi

MAX HRMS membuat karyawan dari nama, email, telepon, jenis kelamin, posisi pekerjaan, departemen, dan perusahaan kandidat, serta menyalin dokumen mereka. Ini diblokir jika kandidat diarsipkan atau ditolak, sudah dikonversi, atau jika pengguna dengan email tersebut sudah ada. Ini adalah jalur langsung yang melewati portal onboarding.

## **Profil kandidat**

Klik nama kandidat untuk membuka profilnya.

![Tab Tentang profil kandidat dengan informasi pribadi dan rekrutmen](media/profile-about.png)

1. Header
2. Roda gigi Aksi
3. Bilah tab
4. Informasi Pribadi
5. Informasi Rekrutmen

Pita di sudut menampilkan **Terpilih**, **Ditolak**, atau **Diarsipkan** bila berlaku. Panah di samping roda gigi berpindah ke kandidat sebelumnya atau berikutnya.

![Menu aksi profil dengan Edit, pelacakan diri, Kirim Email, Permintaan Dokumen, Tambah ke Ditolak, Arsipkan, dan Hapus](media/profile-actions-menu.png)

1. Roda gigi
2. Menunya

*Edit, Lihat pelacakan diri kandidat, Kirim Email, Permintaan Dokumen, Tambah ke Ditolak, Arsipkan, dan Hapus.*

Tab-nya adalah:

| Tab | Apa yang Anda temukan di sana |
|---|---|
| Tentang | Tanggal lahir, jenis kelamin, alamat, rekrutmen, posisi dilamar, tahap saat ini, status surat penawaran, dan apakah mereka hired. |
| Resume | Resume, ditampilkan di halaman. |
| Survei | Jawaban atas survei lowongan. |
| Dokumen | Dokumen yang diminta dan diunggah, dengan tombol setujui dan tolak. |
| Catatan | Catatan untuk kandidat, dengan lampiran. |
| Riwayat | Log perubahan dengan filter untuk model dan tanggal. |
| Penilaian | Penilaian bintang setiap karyawan. |
| Mail Log | Setiap email yang dikirim ke kandidat. |
| Wawancara Terjadwal | Wawancara untuk kandidat ini. |
| Talent Pool | Pool yang diikuti kandidat. |
| Onboarding | Tugas onboarding, setelah ada. |

![Tab Resume yang menampilkan PDF kandidat](media/profile-resume.png)

1. Bilah tab
2. Penampil resume

![Tab Survei dengan jawaban survei kandidat](media/profile-survey.png)

1. Bilah tab
2. Jawabannya

![Tab Dokumen dengan dokumen yang diminta](media/profile-documents.png)

1. Bilah tab
2. Permintaan dokumen

*dengan tombol Buat, lihat, setujui, tolak, dan hapus.*

![Tab Catatan dengan catatan dari perekrut](media/profile-notes.png)

1. Bilah tab
2. Catatannya

Di **Catatan** Anda dapat melampirkan berkas. Catatan dapat ditandai terlihat oleh kandidat, dan kemudian muncul di portal mereka.

![Tab Riwayat dengan log aktivitas](media/profile-history.png)

1. Bilah tab
2. Riwayat aktivitas

Tab Riwayat memerlukan izin *lihat riwayat*.

![Tab Penilaian yang mencantumkan bintang setiap karyawan](media/profile-rating.png)

1. Bilah tab
2. Penilaian setiap karyawan

Setiap karyawan dapat menilai kandidat sekali, dari 0 sampai 5 bintang. Daftar dan tab Penilaian menampilkan rata-rata.

![Tab Mail Log yang mencantumkan email yang dikirim ke kandidat](media/profile-mail-log.png)

1. Bilah tab
2. Email yang terkirim dengan statusnya

*Salinan uji sebelumnya: belum ada email yang dikirim dari demo, sehingga tab Mail Log kosong untuk setiap kandidat di sana.*

![Tab Wawancara Terjadwal pada profil kandidat](media/profile-interviews.png)

1. Bilah tab
2. Wawancara untuk kandidat ini

*dengan Tambah, Edit, dan Hapus.*

![Tab Talent Pool yang menampilkan pool yang diikuti kandidat](media/profile-talent-pool.png)

1. Bilah tab
2. Pool dengan alasannya

![Tab Onboarding tanpa tugas dulu](media/profile-onboarding.png)

1. Bilah tab
2. Area tugas onboarding

*kosong sampai tugas ditugaskan.*
