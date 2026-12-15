# **Posisi Pekerjaan**

Halaman ini termasuk grup **Organization** pada Settings, yang menjelaskan perusahaan: perusahaan apa saja yang ada, bagaimana perusahaan dibagi menjadi departemen, posisi pekerjaan dan peran apa saja yang termasuk di dalamnya, serta hari apa saja yang menjadi hari libur mingguan. Setiap halaman memerlukan izin *view* untuk itemnya masing-masing. Ravi, Sofia, dan Tom tidak dapat membuka satupun.

Sebagian besar halaman Organization berbagi tata letak yang sama: judul halaman, kotak **Search** dan tombol **Create** di bagian atas, kemudian daftar dengan ikon **Edit** dan **Delete** pada setiap baris. Create dan Edit terbuka sebagai jendela di atas halaman. Penghapusan selalu membuka jendela konfirmasi yang mencantumkan semua yang bergantung pada record tersebut.

::: warning Hati-hati
Departemen, posisi pekerjaan, peran pekerjaan, dan perusahaan digunakan oleh record karyawan, kontrak, cuti, dan penggajian. Mengganti nama salah satunya mengubahnya di semua tempat pemakaiannya. Menghapus yang sedang dipakai diblokir kecuali Anda mencentang kotak konfirmasi di jendela hapus; kami tidak pernah menekan Delete.
:::

**Lokasi:** Settings → Organization → Job Positions (`/settings/job-position-view/`).

**Siapa:** Orang dengan izin *view job position*.

![Job Positions dikelompokkan menurut departemen](media/settings-job-positions.png)

1. Kotak pencarian
2. Create
3. Judul kolom
4. Grup departemen
5. Posisi-posisinya
6. Ikon Edit dan Remove-nya

Daftar dikelompokkan menurut departemen. Klik departemen untuk membuka atau menutup grupnya; angka pada lingkaran merah adalah jumlah posisi yang dimilikinya. Contoh memiliki sepuluh posisi: People (HR Administrator, HR Manager, People Coordinator), Finance (2), Sales (2), Design (1), dan Engineering (2). Setiap posisi memiliki ikon **Edit** dan ikon merah **Remove**.

Klik **Create** untuk menambah posisi.

![Jendela Create Job Position](media/settings-job-positions-form.png)

1. Job Position
2. Headcount
3. Department
4. Tombol-tombol Save

- **Job Position** wajib diisi, hingga 50 karakter.
- **Headcount** wajib dan dimulai dari 0. Ikon ⓘ menjelaskannya: berapa banyak orang yang direncanakan untuk posisi tersebut. Rekrutmen hanya dapat membuka sebanyak lowongan yang masih kosong, dan **0 berarti tanpa batas** (dibaca dari kode produk). Jumlah orang yang sudah berada pada posisi dan lowongan yang sudah dibuka dikurangkan dari headcount.
- **Department** wajib dan menerima beberapa departemen. Dibaca dari kode produk: satu posisi dibuat di **setiap** departemen yang Anda pilih, dan departemen yang sudah memiliki posisi dengan nama tersebut dilewati dengan pesan. Jendela edit memiliki satu kotak Department sebagai gantinya.

**Remove.** Membuka jendela hapus untuk HR Administrator (People) mencantumkan **4 record terproteksi**: 2 kontrak, 1 peran pekerjaan, dan 1 record pekerjaan karyawan. Posisi yang sedang dipakai tidak dapat dihapus sampai record-record tersebut dipindahkan.
