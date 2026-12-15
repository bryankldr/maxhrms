# **Master Data: Import Data dan Import History**

Grup Master Data membawa orang, kandidat, saldo cuti, dan aset ke dalam MAX HRMS dari sebuah berkas, serta menyimpan catatan setiap impor.

## **Import Data**

**Settings → Master Data → Import Data** (`/master-import/`). Asisten tiga langkah untuk membawa orang, kandidat, saldo cuti, dan aset ke dalam MAX HRMS dari berkas CSV atau Excel. Tidak ada yang disimpan sampai langkah terakhir.

![Halaman awal Master Data Import](media/settings-import-data.png)

1. Tiga langkah
2. Daftar Data to Import
3. Download Template
4. Continue
5. Tab-tab mode
6. Zona letakkan
7. Daftar Fields
8. Catatan perusahaan

**Apa yang dapat Anda impor**

| Kumpulan data | Apa yang dimaksud satu baris | Bagaimana record yang ada ditemukan | Mode |
|---|---|---|---|
| Employees | Satu orang dengan detail pekerjaan, gaji, dan bank (41 kolom di sini, termasuk bidang informasi tambahan khas workspace ini) | Badge ID, Email, atau Phone | Create, Update, Both |
| Candidates | Pendaftar untuk rekrutmen yang terbuka (15 kolom) | Tidak berlaku | Hanya Create |
| Leave Balances | Satu saldo untuk satu karyawan dan satu jenis cuti (5 kolom) | Badge ID dan Leave Type | Create, Update, Both |
| Assets | Satu aset dalam register (12 kolom) | Serial No. | Create, Update, Both |
| Asset Allocation | Satu aset diberikan kepada satu karyawan (17 kolom) | Badge ID dan Serial No. | Create, Update, Both |

Daftar di (2) hanya menampilkan kumpulan data yang boleh Anda impor. Administrator melihat kelimanya. Seseorang melihat Employees dengan *add employee*, Candidates dengan *add candidate*, Leave Balances dengan *add available leave*, Assets dengan *add asset*, dan Asset Allocation dengan *add asset assignment*. Mode Update dan Both juga memerlukan izin *change* yang sesuai.

**Langkah 1 — Upload.** Pilih kumpulan data. **Download Template** (3) memberikan berkas Excel dengan satu baris contoh dan baris header kuning (dibaca dari kode produk; kami tidak mengunduhnya). Inilah tata letak yang diharapkan halaman, meskipun urutan dan nama kolom apa pun dapat bekerja karena Anda mencocokkannya di langkah 2. Baris **Fields** (7) membuka daftar lengkap kolom, dengan yang wajib ditandai. Pilih mode (5) jika ditawarkan, letakkan atau jelajahi berkasnya (6), dan tekan **Continue** (4), yang aktif setelah berkas dipilih. Berkas harus .csv, .xlsx, atau .xls, hingga 10 MB, dan memiliki setidaknya satu record. Catatan (8) menyatakan ke perusahaan mana baris-baris itu akan masuk: dengan satu perusahaan terpilih, baris tanpa perusahaan masuk ke sana dan baris yang menyebut perusahaan lain ditolak; dengan *All Company* terpilih, baris boleh menyebut perusahaan apa pun dan perusahaan baru dibuat dari namanya.

![Daftar Fields terbuka dengan Update Existing dipilih](media/settings-import-data-fields.png)

1. Tab Update Existing
2. Baris yang menjelaskannya
3. Daftar Fields terbuka dengan yang wajib ditandai

Ketiga mode tersebut: **Create New** menambah record dan melewati yang sudah ada. **Update Existing** menemukan record dan hanya mengubah sel yang diisi lembar; sel kosong membiarkan nilai saat ini. **Create or Update** melakukan keduanya dalam satu impor.

**Langkah 2 — Match Columns.**

![Langkah Match Columns](media/settings-import-data-match.png)

1. Nama berkas dan ukurannya
2. Choose Another File dan Continue
3. Judul-judul tabel
4. Kolom berkas yang dipilih untuk setiap bidang
5. Status Matched atau Skipped
6. Kolom yang tidak digunakan

MAX HRMS mencocokkan kolom Anda dengan bidangnya berdasarkan nama dan alternatif umum ("sex" untuk Gender, "dept" untuk Department) serta menampilkan contoh nilai dari berkas Anda. Ubah pilihan apa pun, atau pilih "Don't Import". Bidang wajib harus dicocokkan sebelum Continue berfungsi. Untuk Employees, satu kolom Full Name dapat menggantikan First Name dan Last Name. Pada mode Update dan Both Anda juga mencentang bidang mana yang menemukan orangnya (Badge ID, Email, Phone); semua bidang yang dicentang harus cocok.

**Langkah 3 — Confirm and Import** (dibaca dari kode produk; kami tidak menjalankan pemeriksaan). MAX HRMS memeriksa setiap baris dan menampilkan baris yang akan dibuat atau diperbarui, baris dengan masalah beserta alasannya, dan apa pun yang akan dibuat di sepanjang jalan (perusahaan, departemen, posisi pekerjaan, kategori, batch). Anda dapat mengoreksi sel pada halaman, mengeluarkan baris, dan mengunduh baris valid, error, atau yang dilewati sebagai lembar. Baris dengan masalah tidak menghentikan yang lain. **Import** kemudian menulis baris yang baik sekaligus; jika sesuatu gagal secara tak terduga, pekerjaan ditandai Failed dan tidak ada yang disimpan. Employees tanpa kolom Password mendapat kata sandi acak yang tidak diketahui siapa pun, sehingga mereka tidak dapat masuk sampai Anda mengirim undangan atau mengatur ulang kata sandi; kata sandi yang Anda berikan dalam lembar disembunyikan di setiap berkas unduhan. Berkas yang diunggah dihapus setelah impor berhasil, jadi koreksi harus diunggah ulang.

**Siapa yang dapat menggunakannya.** Administrator dan orang dengan izin di atas. Sofia diarahkan kembali ke dashboard (teruji). Pekerjaan milik orang yang memulainya: seseorang hanya melihat dan melanjutkan pekerjaannya sendiri, administrator melihat semua.

## **Import History**

**Settings → Master Data → Import History** (`/master-import/history/`). Catatan setiap berkas yang dibawa melalui asisten (100 terakhir).

![Daftar Import History](media/settings-import-history.png)

1. Kotak pencarian
2. New Import
3. Judul-judul kolom
4. Lencana Status
5. Ikon tindakan baris

Kolom: **Data** (kumpulan data mana), **File**, **By**, **When**, **Imported** dan **Errors** (jumlah), serta **Status**.

| Status | Arti | Ikon tindakan |
|---|---|---|
| Uploaded | Berkas tersimpan, belum ada yang dicocokkan | Play: lanjutkan impor |
| Mapped | Kolom dicocokkan, belum diimpor | Play: lanjutkan impor |
| Imported | Selesai (dengan jumlah baris yang ditulis) | Eye: lihat ringkasan; ikon unduh muncul ketika ada baris yang error |
| Failed | Impor berhenti dengan kesalahan dan tidak ada yang tersimpan | Eye: lihat ringkasan |

**New Import** kembali ke langkah pertama. Membuka **View Summary** menampilkan pekerjaan yang selesai:

![Ringkasan impor dengan satu baris tidak diimpor](media/settings-import-history-summary.png)

1. Lencana status
2. Penghitung-penghitungnya
3. Record yang dibuat di sepanjang jalan
4. Baris yang tidak diimpor beserta alasannya
5. Download Error File
6. Import History
7. Upload Corrected Rows atau Start Another Import

Ringkasan menyatakan berapa banyak baris yang dimiliki berkas, berapa yang diimpor, dan berapa yang error, mencantumkan kategori, batch, dan record lain yang dibuat, serta mencantumkan setiap baris yang ditolak beserta masalahnya (di sini "Quantity is required."). **Download Error File** memberikan baris-baris tersebut dengan kolom Errors agar Anda dapat memperbaiki dan mengunggahnya kembali.

**Siapa yang dapat menggunakannya.** Orang yang masuk mana pun dapat membuka halaman, tetapi ia hanya mencantumkan impor miliknya sendiri; Sofia melihat "Nothing has been imported yet." Administrator melihat milik semua orang. Kami hanya membuka entri yang ada dan tidak mengunduh apa pun.
