# **Product Tours**

**Product Tours** adalah panduan pop-up yang menyorot bagian-bagian layar selangkah demi selangkah. Halaman **Manage Tours** adalah tempat administrator menuliskannya.

**Settings → Product Tours → Manage Tours** (`/settings/tours/`). Product tours adalah panduan pop-up yang menyorot bagian-bagian layar selangkah demi selangkah. Halaman ini adalah tempat administrator menuliskannya, sehingga tidak perlu perubahan kode.

![Daftar Product Tours](media/settings-manage-tours.png)

1. Kotak pencarian
2. Create
3. Select dengan jumlah 98
4. Judul-judul kolom
5. Tombol baris Edit, Steps, dan Delete

Daftar menampilkan setiap tour yang dapat dilihat perusahaan ini, 98 di sini dalam dua halaman. Kolom: **Title**, **Key**, **Audience**, **Page**, **Trigger**, **Steps** (jumlahnya), dan **Published**. Anda dapat mencari, mengurutkan menurut Title atau Audience, dan menggunakan tombol Select untuk pemilihan massal. Nilai panjang dipotong dengan "…".

**Membuat tour**

![Formulir Create Tour](media/settings-manage-tours-form.png)

1. Title
2. Key
3. Description
4. Page
5. Match By
6. Audience
7. Trigger
8. Priority
9. Icon
10. Show Progress Bar
11. Allow Close
12. Published
13. Tombol-tombol Save

- **Title** (1) dan **Key** (2) wajib. Kuncinya adalah nama pendek yang stabil seperti `getting-started`, terdiri dari huruf, angka, dan tanda hubung.
- **Description** (3). Catatan opsional untuk penulisnya.
- **Page** (4) dan **Match By** (5). Di mana tour berlaku. *URL name (exact)* menginginkan nama halaman internal, misalnya `dashboard`; *Path starts with* menginginkan awal alamat, misalnya `/employee/`. Kosong berarti halaman mana pun.
- **Audience** (6). Everyone, Admins / Superusers, Reporting managers, atau Employees (non-managers).
- **Trigger** (7). *Auto-start once, then on demand* memulai tour saat pertama kali orang yang cocok membuka halaman dan selanjutnya hanya dari tombol bantuan. *Only from the Help launcher* tidak pernah memulai sendiri.
- **Priority** (8). Bilangan bulat. Ketika beberapa tour cocok dengan sebuah halaman, yang tertinggi dimulai lebih dulu.
- **Icon** (9). Nama ion-icon yang ditampilkan di panel bantuan; bawaan `map-outline`.
- **Show Progress Bar** (10) dan **Allow Close** (11). Aktif secara bawaan.
- **Published** (12). Nonaktif secara bawaan. Tour yang tidak dipublikasikan adalah draf dan tidak dilihat siapa pun.

Kami membuka formulir ini dan formulir edit tour yang ada tanpa menyimpan keduanya.

**Steps.** Tombol daftar **Steps** membuka langkah-langkah sebuah tour:

![Langkah-langkah tour Getting Started](media/settings-manage-tours-steps.png)

1. Tabel langkah
2. Add step

Setiap langkah memiliki **Order**, **Title**, **Description**, **Element Selector** (selektor CSS seperti `#notificationIcon` untuk bagian layar yang disorot; kosong memberikan pesan di tengah), **Position** (Top, Bottom, Left, Right, atau Center, tanpa elemen), **Align** (Start, Center, End), dan **Step Page** opsional untuk tour yang berpindah antar halaman. Setiap langkah memiliki tombol Edit dan Delete. Perubahan pada langkah langsung berlaku bagi pengguna jika tour dipublikasikan.

**Apa yang dilihat pengguna** (dibaca dari kode produk). Orang yang cocok dengan audiens dan halaman melihat tour mulai sendiri (jika trigger-nya menyatakannya) dan dapat membuka atau memutar ulang tour yang cocok dari tombol bantuan di bilah atas. Progres setiap orang (sedang berjalan, selesai, dilewati) diingat, sehingga tour auto-start tidak berulang.

**Hal yang perlu diketahui**

- Menghapus tour menghapus langkah-langkahnya dan progres semua orang di atasnya. Delete meminta konfirmasi.
- Tidak ada yang mencegah dua tour berbagi Key atau Page. Keduanya lalu cocok dengan halaman, jadi gunakan Priority atau batalkan publikasi yang lama.
- Bidang perusahaan ada dalam kode produk (kosong berarti "all companies"), tetapi formulir di workspace ini tidak menampilkannya.

**Siapa yang dapat menggunakannya.** *View tour* membuka halaman, daftar, dan langkah. *Add tour* diperlukan untuk Create, dan, sebagaimana dibangun, juga untuk membuka formulir edit. *Change tour* diperlukan untuk menambah, mengedit, dan menghapus langkah, dan *delete tour* untuk Delete. Sofia diarahkan kembali ke dashboard (teruji).
