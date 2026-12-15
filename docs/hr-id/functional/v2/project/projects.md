# **Proyek**

**Projects** mencantumkan setiap proyek yang dapat Anda lihat, sebagai daftar atau sebagai kartu. Membuka proyek menampilkan papan tugasnya, tersusun menurut tahap.

**Project → Projects** mencantumkan proyek sebagai daftar atau sebagai kartu, dialihkan dengan dua ikon di sebelah kotak pencarian. Anda melihat setiap proyek jika memiliki `project.view_project`. Jika tidak, Anda melihat proyek yang Anda kelola, dan proyek tempat Anda mengelola atau menjadi anggota tugas.

![Daftar Proyek dengan filter status](media/projects-list.png)

*Daftar Projects: setiap proyek, dapat difilter menurut status dengan satu klik.*

Formulir **Create Project** meminta **Name**, **Project Managers**, **Status** (New secara bawaan), **Start Date** dan **End Date** (keduanya dimulai terisi tanggal hari ini), **Project File**, dan **Description** wajib, dengan tombol **Save** dan **Save And Add Another**. Name, Status, Start Date, dan Description wajib. Nama harus unik dalam satu perusahaan. Ketika proyek dari semua perusahaan ditampilkan bersama, kolom dan kolom **Company** muncul. Dengan satu perusahaan terpilih, proyek baru masuk ke perusahaan itu secara otomatis, dan manajer hanya dapat dipilih darinya.

![Formulir Create Project](media/project-create.png)

*Membuat proyek.*

Statusnya adalah **New** (bawaan), **In Progress**, **Completed**, **On Hold**, **Cancelled**, dan **Expired**. Deretan titik status berwarna memfilter daftar dengan satu klik.

## **Daftar proyek**

Kolomnya adalah Name, Project Managers ("None" jika tidak ada), Status, Start Date, End Date, Project File (tombol **View** jika ada berkas terlampir), Description, dan Actions. Strip berwarna di awal setiap baris menampilkan statusnya, dan tombol **Select** memilih baris untuk menu **Actions**. Bilah alat memiliki kotak pencarian (menurut nama), sakelar list / card, **Filter**, **Actions**, dan **Create**.

- **Filter** membuka panel **Filter Projects** dari kanan, dengan kotak "Find a filter". Di bawah *Project* ada **Name or Badge ID** (untuk manajer, misalnya "John, PEP01, PEP02"), **Project Managers**, **Status**, dan **Active** (sakelar arsip). Di bawah *Advanced* ada **Start From** dan **End Till**, dan ada bagian *Group By*, dengan **Clear all** dan **Apply** di bawah. Dua filter lagi, tanggal end-from dan **Overdue** (proyek yang melewati tanggal akhirnya yang tidak Completed, Cancelled, atau Expired), ada tetapi hanya diatur oleh tautan, seperti kartu Projects Ending Soon pada Dashboard.
- **Group by** menawarkan Status dan Archived. Pengelompokan bertingkat juga menawarkan Name, tanggal, dan Company.
- **Create** memerlukan `project.add_project`. **Edit** membuka formulir **Update Project** dengan kolom yang sama, menampilkan berkas saat ini di bawah **Change** dengan tanda silang untuk menghapusnya, dan hanya tombol **Save**. Menu **Actions**, untuk pengguna dengan `project.view_project`, berisi **Import**, **Export** (untuk pengguna dengan akses ekspor), **Archive**, **Un-archive**, dan **Delete** untuk baris yang dipilih.

![Formulir Update Project](media/project-update.png)

*Mengedit proyek. Berkas saat ini tampil di bawah Change, dengan tanda silang untuk menghapusnya.*

- **Archive** menyembunyikan proyek dari daftar normal, dan **Un-archive** mengembalikannya. Anda hanya dapat mengarsipkan proyek yang Anda kelola, dan sisa pilihan dilewati. Dengan baris terpilih, tombol **Select** berubah menjadi **Unselect (2)**, dan memilih **Archive** dari **Actions** menanyakan "Do you really want to archive all the selected projects?" dengan **OK** dan **Cancel**.
- Tombol baris hanya muncul di daftar untuk superuser. Yang pertama, tombol grafik batang, membuka halaman **Timesheet** yang terfilter ke proyek tersebut. Lalu **Edit**, **Archive**, dan **Delete**. **Edit** diaktifkan untuk `project.change_project` atau manajer proyek, **Archive** (atau **Un-Archive**) untuk `project.delete_project` atau manajernya, dan **Delete** hanya untuk `project.delete_project`. Dalam tampilan **card**, tiga tindakan yang sama muncul di menu setiap kartu untuk manajer proyek itu dan superuser.

Mengklik proyek membuka **papan tugasnya** (di bawah) jika Anda mengelolanya, mengelola atau menjadi anggota salah satu tugasnya, atau memiliki `project.view_project`. Perhatikan bahwa papan itu sendiri kemudian memerlukan `project.change_project` atau salah satu peran manajer atau tugas, sehingga pengguna yang hanya memiliki `project.view_project` dapat mengkliknya lalu diberi tahu tidak memiliki izin.

Dalam tampilan **card** setiap proyek adalah kartu dengan inisialnya, nama didahului lencana yang menunjukkan jumlah tugasnya, **Status**, **Start date**, dan **End date**, strip berwarna untuk statusnya, dan menu. Tombol status yang sama berada di atas kartu dan memfilternya.

![Proyek dalam tampilan kartu](media/projects-cards.png)

*Proyek yang sama sebagai kartu, tata letak cepat-glance.*

## **Hal yang perlu diketahui tentang proyek**

- **Membuat proyek menambahkan satu tahap, berjudul "Todo".** Tidak ada tahap "Done" yang disemai bersamanya.
- **Proyek yang tanggal akhirnya sudah lewat menjadi Expired saat disimpan**, bukan pada jadwal. Tidak ada tugas latar belakang yang mengedewasakan proyek. Proyek yang tanggal akhirnya diam-diam terlewat mempertahankan statusnya sampai seseorang menyimpannya lagi.
- Tanggal akhir sebelum tanggal mulai ditolak. Kesalahan saat ini muncul di bawah kolom **Project File** alih-alih di bawah End Date, jadi jika penyimpanan gagal dengan pesan tak terduga di sana, periksa tanggalnya.
- **Penghapusan massal belum menghapus apa pun.** Menghapus melaporkan "N project(s) deleted successfully" dan dengan benar melewati proyek yang tidak Anda kelola, tetapi penghapusan itu sendiri tidak dilakukan. Menghapus satu proyek sekaligus dari menu baris atau kartu berjalan normal.
- **Mengedit dan menghapus memerlukan lebih dari izin.** Mengedit proyek diizinkan bagi manajernya, bagi siapa pun yang mengelola atau menjadi anggota salah satu tugasnya, dan bagi `project.change_project`. Menghapus atau mengarsipkan lebih sempit: hanya manajer proyek itu atau superuser. Hanya memiliki `project.delete_project` tidak cukup.

## **Impor dan ekspor**

- **Import** (memerlukan `project.add_project`) memuat proyek dari file CSV atau Excel. Unduh templatenya terlebih dahulu. Kolomnya adalah Title, Manager Badge ID (beberapa, dipisah koma), Status, Start Date, End Date, Description, dan Company. Title, Status, Start Date, dan Description wajib. Judul yang sudah ada di perusahaan yang sama **memperbarui** proyek tersebut alih-alih membuat yang baru. Baris yang gagal dikembalikan dalam file dengan kolom error yang menyebutkan apa yang salah, dan baris yang valid tetap disimpan. Pop-up **Import Project** memiliki zona jatuh ("Upload a File: Drag and drop files here", menerima `.xlsx`, `.xls`, dan `.csv`), tombol **Download Template** ("Fill in the template and upload it here") yang pertama menanyakan "Do you want to download the template?", dan tombol **Upload**.
- **Export** menulis Title, Managers, Status, Start Date, End Date, dan Description ke Excel, untuk baris yang dipilih atau untuk setiap proyek.

## **Pada profil karyawan**

Profil karyawan memiliki tab **Projects**, terlihat oleh karyawan itu sendiri, manajer pelapornya, dan siapa pun dengan `project.view_project`. Tab ini mencantumkan proyek yang dikelola atau menjadi anggota karyawan tersebut.

## **Papan tugas proyek**

Membuka proyek menampilkan **papan tugasnya**. Kartu header memegang nama dan deskripsi proyek, dropdown **Status** dan tombol edit (pensil) di kanan, dan di bawahnya **Start Date**, **End Date** (dengan penanda merah setelah lewat), dan **Managers** ("No managers assigned" jika tidak ada). Di bawahnya, bagian **Tasks** memiliki kotak pencarian ("Search by Task Name"), sakelar list / card, **Filter**, dan tombol **+ Stage**, dan menampilkan tugas proyek tersusun menurut **Stage**, sebagai kartu atau sebagai daftar. Papan memerlukan `project.change_project`, atau menjadi manajer proyek, atau mengelola atau menjadi anggota salah satu tugasnya.

![Papan tugas proyek dalam tampilan kartu](media/project-task-board.png)

*Papan tugas proyek sendiri: kanban yang hanya mencakup proyek ini, tersusun menurut tahap.*

- **Status** dapat diubah dari dropdown di atas oleh manajer proyek, atau oleh manajer tugas dan anggota proyek. Semua orang yang mengelola proyek atau menjadi anggota salah satu tugasnya diberi tahu tentang perubahan tersebut.
- **+ Stage** menambah kolom. Judul tahap harus unik dalam proyek, dan tahap dapat diedit, dihapus, dan diseret ke urutan baru. Header setiap tahap menampilkan jumlah tugasnya, ikon folder yang melipat atau membuka kolom, **+** untuk menambah tugas, dan menu dengan **Edit** dan **Delete** untuk manajer proyek.
- Setiap kartu tugas menampilkan judulnya, **Assignees** ("Unassigned" jika tidak ada), **End Date** dengan tag terlambat seperti "Overdue by 111 days", **Managers**, dan dropdown **Status** yang mengubah status tugas di tempat. Menu kartu itu sendiri memiliki **Edit** dan **Delete**, dan mengklik kartu membuka detailnya.
- **Add Task** dalam tampilan list membuka formulir **Create Task** lengkap untuk tahap tersebut. Formulir tidak memiliki kolom Project atau Stage, karena keduanya sudah dipilih, dan meminta Title, Task Managers, Task Members, Status, tanggal, Allocated Hours, Task File, dan Description. Dalam tampilan list setiap baris tahap juga memiliki panah lipat dan menu.

![Formulir Create Task dibuka dari tahap](media/task-create-from-board.png)

*Membuat tugas dari tahap. Project dan Stage sudah dipilih.*

- **Add task** (tombol **+** pada tahap di tampilan kartu) membuat tugas dalam tahap itu dengan judul dan task manager-nya, dan tanggal akhirnya diatur ke tanggal akhir proyek. Diizinkan bagi manajer proyek dan pengguna dengan `project.add_task`. Formulir tugas lengkap ada di halaman Tasks.
- Tugas dapat diseret antar tahap dan diurutkan ulang dalam tahap. Dalam tampilan list setiap baris tugas memiliki dropdown **Status** dan dropdown **Stage**, sehingga keduanya dapat diubah di tempat, bersama tombol Edit dan Delete. Tahap panjang memuat lebih banyak kartu saat Anda menggulir, atau per halaman dalam daftar.
- Formulir **Create Project Stage** memiliki **Title** dan sakelar **End Stage**, dengan tombol **Save** dan **Save And Add Another**.

![Formulir Create Project Stage](media/project-stage-create.png)

*Menambahkan tahap ke proyek.*

- **Sebuah tahap dapat ditandai sebagai tahap akhir proyek**, dan hanya satu tahap per proyek yang dapat. Di luar pemeriksaan itu, tanda ini tidak melakukan apa-apa: tidak menyelesaikan proyek atau mewarnai kolom.
- **Tahap yang berisi tugas tidak dapat dihapus.** Pindahkan atau hapus tugasnya terlebih dahulu.
- **Memindahkan tugas diblokir setelah tanggal akhirnya sendiri sudah lewat** ("Cannot update status. Task has already expired."). Edit tanggal akhirnya ke depan terlebih dahulu. Ini berlaku untuk menyeret, untuk dropdown tahap, dan untuk dropdown status di papan.

Membuat dan menghapus tahap dibatasi untuk manajer proyek dan superuser. Mengedit tahap, dan mengurutkan ulang tahap, juga terbuka bagi siapa pun yang mengelola atau menjadi anggota tugas dalam proyek.
