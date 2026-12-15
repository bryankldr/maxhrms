# **Karyawan**

**Employees** adalah daftar semua orang di perusahaan. Halaman ini juga membahas cara membuat karyawan, mengimpor dan mengekspor secara massal, serta mengarsipkan atau menghapus catatan.

## **Daftar karyawan**

Buka **Employee → Employees**. Ini adalah daftar semua orang, diurutkan menurut ID karyawan.

![Daftar karyawan dengan pencarian, saklar tampilan, filter, aksi, create, dan aksi baris](media/employees-list.png)

1. Pencarian
2. Saklar tampilan daftar atau kartu
3. Filter
4. Actions
5. Create
6. Chip filter Offline / Online
7. Ikon aksi baris

Anda dapat mencari berdasarkan nama atau **Badge ID**. Kolom bawaan adalah Employee (dengan Badge ID), Email, Phone, Department, Shift, Reporting Manager, dan Company. Tombol kolom di ujung header menambahkan Job Position, Work Type, Employee Type, Job Role, Date of Joining, dan History. Chip hijau dan abu-abu memfilter orang yang sedang online atau offline. Klik di mana saja pada baris untuk membuka profil.

Ikon di ujung setiap baris adalah, dari kiri ke kanan: **Export Individual Data**, **Allocations**, **Send Mail**, **Archive**, **Edit**, dan **Delete**.

Tampilan kartu menampilkan orang yang sama sebagai kartu dengan foto, nama, Badge ID, email, dan posisi jabatan.

![Karyawan dalam tampilan kartu](media/employees-card-view.png)

1. Saklar
2. Chip online dan offline
3. Kartu karyawan
4. Menu kartu

### **Filter dan kelompok**

![Panel filter karyawan dengan bagian nama, info kerja, dan grup](media/employees-filter-panel.png)

1. Name or Badge ID
2. Grup Work Info
3. Groups & Permissions
4. Apply

Grup **Work Info** memfilter menurut email, perusahaan, reporting manager, departemen, posisi jabatan, shift, employee tag, status aktif, sedang bekerja, hadir pada tanggal, dan status kehadiran (tepat waktu, terlambat, atau pulang awal). **Advanced** memungkinkan Anda menyusun kondisi sendiri, dan **Group By** mengelompokkan daftar menurut posisi jabatan, departemen, shift, work type, job role, reporting manager, atau perusahaan, bertingkat bila Anda mau.

::: info Setelah 2.4.0: filter tersimpan
Dibaca dari sumber 2 Desember 2026; workspace demo belum menjalankannya. Setelah Anda memiliki filter yang Anda sukai, klik ikon **Save filter** pada baris tag filter. Jendela kecil meminta **Title** (hingga 20 karakter), **Colour**, dan kotak centang **Default**. Filter tersimpan kemudian tampil sebagai chip berwarna pada halaman tersebut dan tab-nya, dan tidak di tempat lain. Centang **Default** dan MAX HRMS menerapkan filter itu untuk Anda setiap kali membuka halaman, selama Anda belum mengetik atau memilih filter sendiri. Hanya satu filter per halaman yang dapat menjadi bawaan, dan bawaan baru menggantikan yang lama. **Clear all** tetap menampilkan semua orang, sehingga filter bawaan tidak pernah menjebak Anda. Filter tersimpan milik Anda; orang lain tidak melihatnya. Hal yang sama berlaku pada setiap halaman daftar dan kartu, bukan hanya Employees.
:::

### **Pilih beberapa karyawan**

Centang baris untuk memilihnya. Tiga tombol muncul di atas tabel: **Unselect**, **Select all**, dan **Update**.

![Dua karyawan dipilih dengan tombol Unselect, Select, dan Update](media/employees-selected-rows.png)

1. Tombol pilihan
2. Baris terpilih

**Update** membuka formulir yang mengubah satu atau lebih kolom untuk semua yang dipilih, seperti departemen, posisi jabatan, shift, work type, reporting manager, dan beberapa detail pribadi. MAX HRMS membuat catatan informasi kerja atau bank yang hilang untuk Anda lebih dulu.

### **Menu Actions**

![Menu Actions dengan Import, Export, Archive, Un-archive, Bulk mail, Reset Password, Send Invitation, dan Delete](media/employees-actions-menu.png)

1. Tombol Actions
2. Menunya

Ini bekerja pada karyawan yang dipilih: **Import**, **Export**, **Archive**, **Un-archive**, **Bulk mail**, **Reset Password**, **Send Invitation**, dan **Delete**. Import dan aksi kata sandi memerlukan izin *change employee*, sedangkan arsip dan hapus memerlukan *delete employee*.

## **Membuat karyawan**

Klik **Create** pada halaman Employees. Anda memerlukan izin *add employee*. Formulirnya memiliki empat langkah: **Personal Information**, **Work Information**, **Bank Information**, dan **Additional Information**.

![Langkah 1 Add New Employee dengan identitas dasar, kontak dan alamat, detail pribadi, dan foto](media/employee-create-step1.png)

1. Basic identity
2. Contact & Address
3. Personal Details
4. Foto profil

**Basic Identity** berisi Badge ID, First Name, Last Name, Email, Phone, dan Gender. Nama depan, email, telepon, dan gender wajib. Badge ID terisi sendiri dari awalan perusahaan (misalnya LW-0039) dan bertambah satu untuk setiap orang baru. Klik **Show** di sebelahnya untuk membaca atau mengubahnya. Foto dapat berformat JPG, PNG, atau SVG hingga 5 MB.

**Contact & Address** menampung alamat, negara, provinsi, kota, dan kode pos. **Personal Details** menampung tanggal lahir, kualifikasi, pengalaman, status perkawinan, dan anak.

![Bagian bawah langkah 1 dengan kontak darurat dan tombol Save and Continue](media/employee-create-step1-bottom.png)

1. Emergency Contact
2. Cancel
3. Save & Continue

Klik **Save & Continue**. Ini menyimpan orangnya. MAX HRMS juga membuat loginnya pada saat yang sama:

- Nama pengguna adalah alamat emailnya.
- Kata sandinya acak, sehingga belum ada yang mengetahuinya.
- Mereka mendapat izin melihat dan mengedit profilnya sendiri.
- Email undangan berjudul "Access your HRMS Portal" dikirim. Pada uji kami sebelumnya di salinan lokal, ia muncul sebagai *Failed* pada tab **Mail Log** karena belum ada mail server yang diatur.

![Langkah Work Information dengan posisi, detail kepegawaian, dan pelaporan](media/employee-create-step2.png)

1. Position
2. Employment Details
3. Reporting & Location

**Work Information** mengatur departemen, posisi jabatan, job role, work type, employee type, shift, perusahaan, reporting manager, lokasi kerja, dan tag. Tangkapan layar Work Information dan Bank Information menampilkan langkah yang sama dibuka dengan **Edit** pada karyawan yang sudah ada (Priya Nair), karena langkah berikutnya memerlukan orang yang sudah tersimpan. Tidak ada yang diubah atau disimpan. Daftar posisi jabatan menyempit setelah Anda memilih departemen. Anda dapat membuat departemen, posisi, role, work type, employee type, atau shift yang belum ada langsung dari drop-down tanpa meninggalkan formulir.

![Bagian bawah langkah informasi kerja dengan kontak, tanggal bergabung, dan gaji dari kontrak](media/employee-create-step2-bottom.png)

1. Contact & Compensation
2. Cancel
3. Save

Di sini Anda menambahkan email dan telepon kerja, **Joining Date**, dan **Contract End Date** opsional. Basic Salary, Monthly CTC, dan Salary Per Hour ditampilkan tetapi tidak dapat diketik. Mereka berasal dari kontrak karyawan. Gunakan **Edit in contract** untuk mengubahnya.

Ketika Anda menyimpan informasi kerja pada karyawan yang sudah ada, MAX HRMS menanyakan alasannya.

![Dialog alasan perubahan dengan judul, deskripsi, highlight, dan tag](media/employee-save-reason.png)

1. Updation title
2. Description
3. Highlight
4. Tag
5. Save

Alasan disimpan pada tab **History**. Aktifkan **Updation highlight** untuk menandai perubahan penting.

![Langkah Bank Information dengan informasi rekening dan alamat bank](media/employee-create-step3.png)

1. Account Information
2. Bank Address
3. Cancel / Save

**Bank Information** memerlukan nama bank, nomor rekening, cabang, bank code #1, dan alamat. Bank code #2, negara, provinsi, dan kota bersifat opsional. Setelah disimpan karyawan langsung muncul pada daftar.

Langkah keempat, **Additional Information**, menampung kolom tambahan yang didefinisikan perusahaan Anda di **Configuration → Additional Info Fields** (lihat [Konfigurasi](/hr-id/functional/v2/employee/configuration)). Pada workspace demo ia menampilkan Badge number wajib, tempat parkir, ukuran kaos, tanggal sertifikasi forklift, unggahan buku panduan, dan hal serupa. Kolom yang sama muncul sebagai kartu **Additional Information** di bawah Bank Information pada profil. Bila belum ada yang mendefinisikan kolom tambahan, Anda tidak akan melihat langkah ini.

![Bagian Additional Information pada formulir karyawan dengan kolom wajib, dropdown, tanggal, dan unggah file](media/employee-create-step4.png)

1. Bagian Additional Information
2. Kolom teks wajib dengan teks bantuannya
3. Dropdown
4. Kolom tanggal
5. Unggah file
6. Cancel dan Save

Setiap kolom tambahan digambar sesuai tipenya: kotak teks, kotak angka, pemilih tanggal, drop-down, drop-down Yes / No, area teks lebih besar, atau unggah file. Bintang merah menandai kolom wajib, dan garis abu-abu kecil di bawah kolom adalah teks bantuan yang ditulis pembuatnya, misalnya "Printed on the building access card". Bagian ini memiliki tombol **Save** sendiri, seperti langkah lainnya. Kolom yang dibiarkan kosong cukup menampilkan **Not set** pada profil.

## **Mengimpor dan mengekspor karyawan**

### **Import**

Pilih **Actions → Import**. Ini membuka wizard **Master Data Import** dengan *Employees* sudah dipilih.

![Halaman Master Data Import diatur ke Employees dengan template, saklar mode, dan area unggah](media/employees-import-page.png)

1. Data yang diimpor
2. Download Template
3. Tiga mode
4. Area unggah
5. Daftar kolom

1. Klik **Download Template**. Mencakup detail pribadi, informasi kerja, dan detail bank sekaligus. Buka daftar **Fields** untuk melihatnya (menampilkan 41 kolom pada workspace demo); yang wajib ditandai.
2. Pilih mode: **Create New** (Badge ID dan email yang sudah ada dilewati), **Update Existing**, atau **Create or Update**.
3. Letakkan file CSV atau Excel (hingga 10 MB). Belum ada yang disimpan.
4. Cocokkan kolom Anda dengan milik MAX HRMS, perbaiki apa yang ditandai, dan konfirmasi.

Import memerlukan izin *change employee*. Catatan pada halaman mengingatkan bahwa baris tanpa perusahaan masuk ke perusahaan tempat Anda bekerja, dan baris yang menyebut perusahaan lain ditolak. **Settings → Master Data → Import History** mencantumkan impor sebelumnya.

### **Export**

Pilih **Actions → Export**. Ekspor berlaku untuk orang yang dipilih, atau untuk seluruh daftar yang difilter bila tidak ada yang dipilih.

![Jendela Export Employees dengan nama file, format, pemilih kolom, dan urutan ekspor](media/employees-export-dialog.png)

1. Nama file
2. Format
3. Kolom yang tersedia
4. Urutan ekspor
5. Export

Ketik nama file atau biarkan kosong, pilih **Excel, CSV, atau PDF**, centang kolomnya, dan seret ke urutan yang Anda mau. Karyawan hanya melihat ini bila akses ekspor diizinkan untuk mereka (lihat [Pengaturan yang memengaruhi karyawan](/hr-id/functional/v2/employee/configuration)).

## **Arsip, hapus, dan ganti**

**Archive** menghapus karyawan dari daftar tetapi menyimpan semua catatannya, dan menghentikan mereka masuk. **Un-Archive** memulihkannya. **Delete** menghapusnya untuk selamanya dan dapat ditolak bila catatan lain bergantung pada karyawan tersebut.

Pengarsipan diblokir selama orang itu masih memegang tanggung jawab, seperti menjadi reporting manager seseorang, atau manajer tahap rekrutmen atau onboarding. MAX HRMS kemudian menampilkan jendela **Can't Archive** dan meminta Anda memilih pengganti.

![Jendela Can't Archive dengan pilihan Replace Employee](media/employees-archive-blocked.png)

1. Pesan
2. Tabel Replace Employee
3. Cancel / Submit

Pilih orang yang mengambil alih dan klik **Submit**. Lalu pengarsipan berjalan. MAX HRMS juga mencegah Anda mengarsipkan superuser terakhir.

Satu tangkapan layar ini berasal dari salinan lokal sebelumnya (sehingga nama-namanya berbeda dari halaman lainnya). Membuka jendela berarti menekan Archive, dan kami tidak ingin mengarsipkan siapa pun di workspace demo bersama.
