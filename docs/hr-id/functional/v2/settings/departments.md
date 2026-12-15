# **Departemen**

Halaman ini termasuk grup **Organization** pada Settings, yang menjelaskan perusahaan: perusahaan apa saja yang ada, bagaimana perusahaan dibagi menjadi departemen, posisi pekerjaan dan peran apa saja yang termasuk di dalamnya, serta hari apa saja yang menjadi hari libur mingguan. Setiap halaman memerlukan izin *view* untuk itemnya masing-masing. Ravi, Sofia, dan Tom tidak dapat membuka satupun.

Sebagian besar halaman Organization berbagi tata letak yang sama: judul halaman, kotak **Search** dan tombol **Create** di bagian atas, kemudian daftar dengan ikon **Edit** dan **Delete** pada setiap baris. Create dan Edit terbuka sebagai jendela di atas halaman. Penghapusan selalu membuka jendela konfirmasi yang mencantumkan semua yang bergantung pada record tersebut.

::: warning Hati-hati
Departemen, posisi pekerjaan, peran pekerjaan, dan perusahaan digunakan oleh record karyawan, kontrak, cuti, dan penggajian. Mengganti nama salah satunya mengubahnya di semua tempat pemakaiannya. Menghapus yang sedang dipakai diblokir kecuali Anda mencentang kotak konfirmasi di jendela hapus; kami tidak pernah menekan Delete.
:::

**Lokasi:** Settings → Organization → Departments (`/settings/department-view/`).

**Siapa:** Orang dengan izin *view department*. Membuat, mengedit, dan menghapus memerlukan izin *add*, *change*, dan *delete* yang sesuai.

![Daftar Departments](media/settings-departments.png)

1. Kotak pencarian
2. Create
3. Kolom department
4. Kolom manager
5. Tindakan-tindakannya

Tabel mencantumkan **Department**, **Manager**, dan **Actions**. Perusahaan contoh memiliki lima departemen: People, Finance, Sales, Design, dan Engineering. Kolom **Manager** berasal dari manajer departemen modul Helpdesk, dan People menampilkan dua nama (Daniel Okafor, Maya Chen). Tanda strip berarti tidak ada manajer. Kotak centang kecil dan tombol **Select** memilih baris, tetapi tidak ada aksi massal yang muncul pada halaman ini, jadi Anda boleh mengabaikannya.

Klik **Create** untuk menambah departemen.

![Jendela Create Department](media/settings-departments-form.png)

1. Nama departemen
2. Manajer
3. Tombol-tombol Save

- **Department** wajib diisi, hingga 50 karakter. Nama departemen yang sudah ada di perusahaan ditolak dengan pesan "This department already exists in this company" (dibaca dari kode produk).
- **Manager** opsional dan menawarkan setiap karyawan. Ikon ⓘ kecil menjelaskan bahwa manajer yang dipilih di sini juga tampil di bagian manajer departemen Helpdesk.
- **Save And Add Another** menyimpan dan mengosongkan formulir. Jendela edit menampilkan dua bidang yang sama dengan satu tombol **Save**.

::: warning Hati-hati
Jika sebuah departemen memiliki lebih dari satu manajer, jendela edit hanya menampilkan salah satunya. Pada contoh, People memiliki dua manajer dalam daftar, tetapi jendela editnya hanya menampilkan Daniel Okafor. Dibaca dari kode produk: menyimpan jendela tersebut mengganti semua manajer dengan yang ditampilkan, sehingga Maya Chen akan dihapus. Ubah manajer departemen seperti itu hanya jika memang Anda maksudkan.
:::

**Delete.** Klik ikon merah untuk membuka jendela **Delete Confirmation**. Untuk Engineering tampilannya seperti ini:

![Jendela Delete Confirmation untuk departemen Engineering](media/settings-departments-delete.png)

1. Pesan
2. Tab-tab modul
3. Protected Records
4. Other Related Records
5. Tiga kotak konfirmasi
6. Delete dan Cancel

Engineering dilindungi oleh **43 record**: 2 posisi pekerjaan, 14 record pekerjaan karyawan, dan 27 kontrak. Selanjutnya **20 record terkait** juga akan terpengaruh (entri roster, kondisi persetujuan, pengumuman, hari libur, kebijakan, dan manajer departemen). Jendela menyatakan bahwa Anda harus mengambil tindakan manual untuk record terproteksi terlebih dahulu. Tombol Delete dalam keadaan abu-abu di jendela dan dimaksudkan aktif hanya setelah tiga kotak dicentang (kami tidak mencentangnya). Dalam praktiknya: pindahkan orang dan posisi pekerjaan ke departemen lain terlebih dahulu, lalu hapus yang kosong. Kami menutup jendela tanpa menghapus.
