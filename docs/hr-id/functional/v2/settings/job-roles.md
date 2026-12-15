# **Peran Pekerjaan**

Halaman ini termasuk grup **Organization** pada Settings, yang menjelaskan perusahaan: perusahaan apa saja yang ada, bagaimana perusahaan dibagi menjadi departemen, posisi pekerjaan dan peran apa saja yang termasuk di dalamnya, serta hari apa saja yang menjadi hari libur mingguan. Setiap halaman memerlukan izin *view* untuk itemnya masing-masing. Ravi, Sofia, dan Tom tidak dapat membuka satupun.

Sebagian besar halaman Organization berbagi tata letak yang sama: judul halaman, kotak **Search** dan tombol **Create** di bagian atas, kemudian daftar dengan ikon **Edit** dan **Delete** pada setiap baris. Create dan Edit terbuka sebagai jendela di atas halaman. Penghapusan selalu membuka jendela konfirmasi yang mencantumkan semua yang bergantung pada record tersebut.

::: warning Hati-hati
Departemen, posisi pekerjaan, peran pekerjaan, dan perusahaan digunakan oleh record karyawan, kontrak, cuti, dan penggajian. Mengganti nama salah satunya mengubahnya di semua tempat pemakaiannya. Menghapus yang sedang dipakai diblokir kecuali Anda mencentang kotak konfirmasi di jendela hapus; kami tidak pernah menekan Delete.
:::

**Lokasi:** Settings → Organization → Job Roles (`/settings/job-role-view/`).

**Siapa:** Orang dengan izin *view job role*.

**Job role** adalah judul yang lebih spesifik di bawah sebuah posisi pekerjaan. Misalnya, posisi *People Coordinator* memiliki peran *Recruiting Coordinator* dan *Onboarding Coordinator*.

![Job Roles dikelompokkan menurut posisi pekerjaan](media/settings-job-roles.png)

1. Kotak pencarian
2. Create
3. Judul kolom
4. Grup posisi pekerjaan
5. Peran-perannya
6. Ikon Edit dan Remove-nya

Daftar dikelompokkan menurut posisi pekerjaan, ditulis sebagai "Position - (Department)". Contoh memiliki sepuluh grup dan 20 peran, misalnya Developer (5 peran) di bawah Engineering dan Sales Executive (3) di bawah Sales. Buka grup untuk melihat peran-perannya.

Klik **Create** untuk menambah peran.

![Jendela Create Job Role](media/settings-job-roles-form.png)

1. Job Role
2. Job Position
3. Tombol-tombol Save

**Job Role** wajib diisi, hingga 50 karakter. **Job Position** wajib dan menerima beberapa posisi. Dibaca dari kode produk: satu peran dibuat untuk **setiap** posisi yang Anda pilih. Nama peran yang sama tidak dapat digunakan dua kali di bawah satu posisi. Jendela edit memiliki satu kotak Job Position.
