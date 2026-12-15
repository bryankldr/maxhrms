# **Tugas Onboarding**

**Tugas Onboarding** adalah pipeline tahap dan tugas yang dilalui setiap karyawan baru.

## **Pipeline onboarding**

Buka **Onboarding → Tugas Onboarding**. Ada satu tab per lowongan, dan jumlah kandidat pada setiap tab. Lowongan yang ditutup disembunyikan secara bawaan.

Lowongan baru dimulai dengan satu tahap bernama **Initial**. Lowongan pada workspace demo disiapkan dengan empat tahap: Paperwork, IT Setup, Payroll dan Benefits, dan First Week.

![Pipeline dalam tampilan daftar dengan tahap, baris kandidat, kolom tugas, dropdown status, dan aksi baris](media/pipeline-list-view.png)

1. Tab-tab lowongan
2. Menu Aksi lowongan
3. Tahap-tahap
4. Kolom-kolom tugas
5. Dropdown status tugas
6. Dropdown Tahap
7. Ikon baris

*Tabelnya lebih lebar dari layar: tabel menggulir ke samping di dalam bingkainya, kolom Aksi tetap di tempat di kanan, dan kolom tugas ketiga serta tombol + Tugas berada lebih jauh ke kanan, di luar pandangan pada gambar ini.*

**Tampilan daftar** memiliki akordeon untuk setiap tahap dengan tabel kandidat di dalamnya. Setiap baris kandidat menampilkan email mereka, dropdown **Tahap**, dan satu kolom untuk setiap tugas pada tahap tersebut, masing-masing dengan dropdown statusnya sendiri. Sakelar di kanan atas mengubah antara daftar dan **tampilan kartu**, dan MAX HRMS mengingat pilihan Anda.

![Pipeline dalam tampilan kartu dengan satu kolom untuk setiap tahap](media/pipeline-card-view.png)

1. Tab-tab lowongan
2. Aksi lowongan
3. Sakelar tampilan
4. Header kolom tahap
5. Kartu kandidat
6. Menu tahap

Tampilan kartu memiliki satu kolom per tahap. Seret kartu ke kolom lain untuk memindahkan kandidat.

### **Menambahkan tahap**

Klik tombol **Aksi** pada lowongan.

![Menu Aksi lowongan dengan Tambah Tahap dan Kelola Urutan Tahap](media/pipeline-recruitment-actions-menu.png)

1. Tombol Aksi
2. Menunya

*Menu ini berisi Tambah Tahap dan Kelola Urutan Tahap.*

Pilih **Tambah Tahap**.

![Formulir Buat Tahap dengan judul, manajer tahap, dan sakelar tahap akhir](media/pipeline-add-stage.png)

1. Judul Tahap
2. Manajer Tahap
3. Tahap Akhir
4. Tombol Simpan

Ketik judul dan cari satu atau lebih **Manajer Tahap** berdasarkan nama. Mereka adalah orang yang bertanggung jawab atas kandidat di tahap ini. Aktifkan **Tahap Akhir** untuk yang terakhir. Memindahkan kandidat ke tahap akhir menyelesaikan onboarding mereka. Gunakan **Simpan Dan Tambah Lainnya** untuk membuat beberapa sekaligus.

### **Mengatur urutan**

Tahap baru belum memiliki urutan. Dalam pengujian kami, tahap-tahap itu menampilkan "Tidak ada" dalam daftar urutan dan tetap demikian sampai kami menyimpannya. Pada workspace demo, keempat tahap sudah memiliki urutan, bernomor 0 sampai 3.

![Jendela Perbarui Urutan Tahap yang mencantumkan tahap-tahap dengan pegangan seret](media/pipeline-stage-order.png)

1. Daftar tahap
2. Pegangan seret
3. Simpan

Pilih **Aksi → Kelola Urutan Tahap**, seret tahap ke urutan yang Anda inginkan, dan klik **Simpan**. Lakukan ini sekali setelah menambahkan tahap. Urutan ini juga menentukan arti "bergerak maju" untuk pemeriksaan tugas wajib di bawah.

### **Menu tahap**

![Menu Aksi tahap dengan Edit, Surat Massal, Kirim Portal, dan Hapus](media/pipeline-stage-actions-menu.png)

1. Tombol Aksi tahap
2. Menunya

*Menu ini berisi Edit, Surat Massal, Kirim Portal, dan Hapus.*

Dalam tampilan daftar, setiap tahap memiliki tombol **Aksi** dengan **Edit** (ganti nama, ubah manajer atau pengaturan tahap akhir), **Surat Massal**, **Kirim Portal**, dan **Hapus**. Dalam tampilan kartu, opsi yang sama ada pada menu tiga titik kolom tahap.

![Menu kolom tahap dalam tampilan kartu](media/pipeline-stage-menu.png)

1. Tombol menu
2. Opsi-opsinya

*Opsi-opsinya adalah Edit, Surat Massal, dan Hapus.*

### **Menambahkan tugas**

Tugas dimiliki oleh suatu tahap. Dalam tampilan daftar, klik **+ Tugas** pada tabel tahap. Tombol ini berada di ujung kanan header tabel, setelah kolom tugas terakhir, sehingga Anda menggulir tabel ke samping untuk mencapainya.

![Formulir Buat Tugas dengan kandidat, judul, manajer, dan sakelar wajib](media/pipeline-add-task.png)

1. Kandidat
2. Judul Tugas
3. Manajer Tugas
4. Wajib
5. Tombol Simpan

Kandidat di tahap tersebut diisi untuk Anda. Ketik **Judul Tugas**, cari **Manajer Tugas** (orang yang memeriksa bahwa tugas diselesaikan), dan aktifkan **Wajib** jika tugas harus selesai sebelum kandidat melanjutkan. Setiap tugas menjadi kolom dalam tabel dan setiap kandidat mendapatkan salinannya sendiri. Ikon pensil dan tempat sampah di samping nama tugas mengedit atau menghapusnya.

Tugas kandidat memiliki satu dari lima status: **Todo**, **Terjadwal**, **Sedang Berjalan**, **Tersendat**, atau **Selesai**. Ubah status dari dropdown dalam tabel. Warna dropdown mengikuti status.

### **Tugas wajib menahan kandidat**

Saat Anda menyeret kartu ke tahap berikutnya dalam tampilan kartu, MAX HRMS memeriksa tugas wajib kandidat.

![Pesan Tidak Dapat Mengubah Tahap yang menyebut tugas wajib yang belum selesai](media/pipeline-required-task-block.png)

1. Pesannya
2. Ok

*Pesan ini menyebut tugas wajib yang belum selesai, di sini formulir I-9 dan W-4.*

Jika tugas wajib pada tahap kandidat saat ini belum Selesai, perpindahan ditolak dan pesan menyebut tugas atau tugas-tugasnya. Pada gambar kami menyeret Carlos Mendoza dari Paperwork ke arah IT Setup dan perpindahan ditolak, sehingga ia tetap berada di tempatnya. (Untuk gambar ini kami juga memblokir permintaan simpan browser, sehingga bahkan perpindahan yang diizinkan tidak dapat mengubah apa pun pada workspace bersama.) Tandai tugas sebagai Selesai dan seret lagi.

Dua hal yang perlu diketahui di 2.4.0:

- Pemeriksaan berjalan saat Anda **menyeret kartu**. Mengubah tahap dari **dropdown Tahap di tampilan daftar** tidak diblokir.
- Pemeriksaan hanya berfungsi setelah tahap-tahap memiliki urutan. Dalam pengujian kami, tahap yang belum pernah diberi urutan membiarkan kandidat lewat. Simpan urutannya terlebih dahulu (lihat di atas).

### **Catatan, email, dan alokasi**

![Panel catatan untuk kandidat dengan catatan yang sudah ada dan sakelar terlihat oleh kandidat](media/pipeline-view-note.png)

1. Kotak catatan
2. Tambah catatan
3. Catatan yang sudah ada
4. Sakelar yang menampilkannya kepada kandidat

Tiga ikon terakhir pada baris kandidat, serta menu kartu, membuka:

- **Alokasi** membuka jendela alokasi untuk menyiapkan kebijakan cuti, aset, tunjangan, dan potongan untuk kandidat sebelum mereka menjadi karyawan. Membukanya membuat catatan karyawan placeholder untuk kandidat (lihat [Apa yang terjadi setelah portal](/hr-id/functional/v2/onboarding/candidate-portal)).
- **Kirim Email** membuka jendela email yang digunakan di Rekrutmen.
- **Lihat Catatan** membuka panel catatan. Catatan dapat ditampilkan kepada kandidat dengan mengaktifkan sakelarnya.

![Menu kartu dengan Alokasi, Kirim Email, Lihat Catatan, dan Permintaan Dokumen](media/pipeline-card-menu.png)

1. Tombol tiga titik pada kartu
2. Menunya

*Menu ini berisi Alokasi, Kirim Email, Lihat Catatan, dan Permintaan Dokumen.*

**Permintaan Dokumen** meminta kandidat mengunggah berkas, seperti bukti identitas. Permintaan muncul pada tab **Dokumen** profil mereka.

## **Profil kandidat dan karyawan**

Klik nama kandidat untuk membuka profilnya. Profil rekrutmen memiliki tab **Onboarding**.

![Tab Onboarding profil kandidat yang mencantumkan tugas dengan dropdown status berwarna](media/candidate-onboarding-tab.png)

1. Tab Onboarding
2. Daftar tugas
3. Dropdown status

Tab ini mencantumkan tugas kandidat (sembilan di sini) dan memungkinkan Anda mengubah setiap status. Pita di sudut profil berbunyi **Terpilih**.

![Tab Onboarding profil karyawan](media/employee-onboarding-tab.png)

1. Tab Onboarding pada profil karyawan
2. Daftar tugasnya

*Profil yang ditampilkan adalah milik Priya Nair.*

Setelah kandidat menjadi karyawan, tugas yang sama muncul pada tab **Onboarding** profil karyawan. Karyawan yang tidak melalui rekrutmen melihat catatan bahwa mereka tidak di-onboarding melalui kandidat.
