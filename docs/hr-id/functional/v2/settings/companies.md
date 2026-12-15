# **Perusahaan**

Halaman ini termasuk grup **Organization** pada Settings, yang menjelaskan perusahaan: perusahaan apa saja yang ada, bagaimana perusahaan dibagi menjadi departemen, posisi pekerjaan dan peran apa saja yang termasuk di dalamnya, serta hari apa saja yang menjadi hari libur mingguan. Setiap halaman memerlukan izin *view* untuk itemnya masing-masing. Ravi, Sofia, dan Tom tidak dapat membuka satupun.

Sebagian besar halaman Organization berbagi tata letak yang sama: judul halaman, kotak **Search** dan tombol **Create** di bagian atas, kemudian daftar dengan ikon **Edit** dan **Delete** pada setiap baris. Create dan Edit terbuka sebagai jendela di atas halaman. Penghapusan selalu membuka jendela konfirmasi yang mencantumkan semua yang bergantung pada record tersebut.

::: warning Hati-hati
Departemen, posisi pekerjaan, peran pekerjaan, dan perusahaan digunakan oleh record karyawan, kontrak, cuti, dan penggajian. Mengganti nama salah satunya mengubahnya di semua tempat pemakaiannya. Menghapus yang sedang dipakai diblokir kecuali Anda mencentang kotak konfirmasi di jendela hapus; kami tidak pernah menekan Delete.
:::

**Lokasi:** Settings → Organization → Companies (`/settings/company-view/`).

**Siapa:** Orang dengan izin *view company*. Membuat, mengedit, dan menghapus memerlukan izin *add*, *change*, dan *delete company*.

![Daftar Companies](media/settings-companies.png)

1. Kotak pencarian
2. Create
3. Tabel perusahaan
4. Ikon edit dan hapus

Tabel memiliki kolom **Company** (logo dan nama), **Hq**, **Address**, **Country**, **State**, **City**, **Zip**, dan **Actions**. Ikon di akhir judul kolom Actions memilih kolom mana yang ditampilkan. Perusahaan contoh memiliki satu perusahaan, Lakeside Works Inc., yang ditandai sebagai headquarters, di 400 W Lakeside Ave, Chicago. Tombol kecil **Select** di atas tabel memilih baris; dengan satu baris terpilih, tombol **Update** muncul yang mengubah negara, provinsi, kota, dan kode pos untuk semua perusahaan terpilih sekaligus (dibaca dari kode produk).

Klik **Create** untuk menambah perusahaan.

![Jendela Create Company](media/settings-companies-form.png)

1. Logo
2. Name
3. Hq
4. Address
5. Country
6. State
7. City
8. Zip
9. Tombol-tombol Save

| Bidang | Apa yang diisi |
|---|---|
| Logo | Opsional. Gambar perusahaan. JPG, JPEG, PNG, WEBP, atau SVG, hingga 5 MB (dibaca dari kode produk). Tanpa logo, gambar MAX HRMS bawaan ditampilkan. |
| Name | Wajib, hingga 50 karakter. |
| Hq | Sakelar yang menandai perusahaan sebagai headquarters. |
| Address | Wajib. |
| Country | Wajib. Pilih dari daftar. |
| State | Wajib. Daftarnya bergantung pada negara, jadi pilih negara terlebih dahulu. |
| City | Wajib. |
| Zip | Wajib, hingga 20 karakter. |

Nama perusahaan beserta alamatnya harus unik (dibaca dari kode produk). **Save And Add Another** menyimpan dan membuka formulir kosong. Mengedit perusahaan membuka formulir yang sama dengan nilainya dan satu tombol **Save**.

**Delete.** Jendela hapus untuk Lakeside Works Inc. mencantumkan **392 record terproteksi dan 474 record terkait lainnya**, misalnya 38 record pekerjaan karyawan, 25 tunjangan, 39 potongan, 12 hari libur, 6 batch penggajian, 4 rekrutmen, 8 proyek, dan 5 perangkat biometrik. Itu menunjukkan betapa banyak yang bergantung pada satu perusahaan. Jangan hapus perusahaan yang memiliki karyawan atau penggajian.
