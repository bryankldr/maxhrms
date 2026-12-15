# **Tugas**

**Tasks** mencantumkan tugas dari setiap proyek yang dapat Anda lihat, sebagai papan menurut status atau sebagai daftar.

**Project → Tasks** adalah daftar tugas dari setiap proyek. Halaman dibuka sebagai papan **card** dengan satu kolom per **Status** (To Do, In Progress, Completed, Expired), masing-masing dengan lencana hitungan dan panah lipat, dengan tampilan **list** di sampingnya.

![Papan Tasks dengan satu kolom per status](media/tasks-board.png)

*Halaman Tasks dibuka sebagai papan dengan satu kolom per Status.*

Anda melihat setiap tugas jika memiliki `project.view_task`. Jika tidak, Anda melihat tugas yang Anda kelola atau menjadi anggotanya, tugas dari proyek yang Anda kelola, dan tugas yang dikelola atau menjadi anggota bawahan langsung Anda, beserta tugas dari proyek yang dikelola bawahan Anda.

## **Dua kolom, bukan satu**

Tugas membawa **dua kolom kemajuan terpisah yang tidak sinkron**:

- **Stage** adalah kolom tempat tugas berada pada papan proyeknya sendiri.
- **Status** (To Do, In Progress, Completed, Expired) adalah yang menjadi dasar pengelompokan dan penyeretan kolom halaman ini.

Memindahkan tugas di halaman ini hanya mengubah **Status**-nya, dan memindahkannya di papan proyeknya hanya mengubah **Stage**-nya. Tugas dapat dengan mudah "Completed" di stage sementara masih berada di status "To Do", atau sebaliknya. Jika laporan atau filter tampak salah, periksa mana dari keduanya yang dibaca.

Kedua papan juga menjaga pemindahan secara berbeda. Papan proyek menolak memindahkan tugas yang tanggal akhirnya sudah lewat. **Menyeret kartu ke status baru di halaman ini tidak memiliki penjaga tersebut** dan tidak ada pemeriksaan izin selain dapat melihat kartu, sehingga siapa pun yang dapat melihat tugas dapat memindahkannya.

## **Halaman tugas**

Bilah alat memiliki kotak pencarian, **Filter**, sakelar card / list, **Actions**, dan **Create**.

- **Filter** membuka panel **Filter Tasks** dari kanan, dengan kotak "Find a filter". Di bawah *Task* ada **Project**, **Project Stage**, **Task Managers**, dan **Task Members**. Di bawah *Advanced* ada **Status**, **Active** (sakelar arsip), **End Date From**, dan **End Date Till**, dan ada bagian *Group By*, dengan **Clear all** dan **Apply** di bawah. Opsi **Open** (hanya To Do dan In Progress) dan rentang periode juga ada tetapi hanya diatur oleh tautan, seperti kartu Dashboard. Dropdown **Quick filter** di atas papan memfilter menurut tanggal akhir.
- **Group by** menawarkan Project, Stage, dan Status.
- **Create** ditampilkan kepada siapa pun yang mengelola proyek, dan kepada pengguna dengan `project.add_task`.
- **Actions**, untuk pengguna dengan `project.view_task`, berisi **Archive**, **Un-Archive**, dan **Delete** untuk baris yang dipilih. Tindakan massal ini tidak memeriksa apa pun selain ketersediaan menu tersebut.
- Setiap kartu menampilkan judul tugas, proyek, tahap, anggotanya sebagai foto kecil ("Unassigned" jika tidak ada), manajernya, menu, dan **chip jatuh tempo** dengan tanggal akhir dan seberapa jauhnya: "Overdue by 111 days" berwarna merah, "Due today", "Due tomorrow" dan apa pun dalam 2 hari ke depan berwarna kuning, dan abu-abu untuk tanggal lebih jauh seperti "Due in 31 days". Tugas Completed hanya menampilkan tanggal. Tugas Expired tetap menampilkan seberapa terlambatnya.
- Daftar dibuka dikelompokkan per **Status**, dengan tautan **Add level** untuk menambah kelompok bertingkat, **Save** untuk menyimpan pengelompokan, **Expand All** dan **Collapse All**, dan tombol **Select** yang menampilkan berapa tugas yang dapat dipilih. Empat tombol status (**To Do**, **In progress**, **Completed**, **Expired**) memfilter menurut status, dan dropdown **Quick filter** memfilter menurut tanggal akhir.
- Kolom daftar adalah Title, Project, Project Stage, Task Managers, Task Members, End Date, Status, Description, dan Actions. Tombol baris adalah **Archive**, **Edit**, dan **Delete**, dan mengklik baris membuka pop-up detail tugas.

## **Sebuah tugas**

Formulir **Create Task** meminta **Title**, **Project**, dan **Project Stage** (semua wajib), **Task Managers**, **Task Members**, **Status** (To Do secara bawaan), **Start Date** dan **End Date** (keduanya dimulai terisi tanggal hari ini), **Allocated Hours** (`00:00` secara bawaan), **Task File**, dan **Description** wajib. Formulir memiliki tombol **Save** dan **Save And Add Another**. Judul harus unik dalam proyek. Ketika proyek dipilih dalam formulir, daftar tahap dan pemilih manajer serta anggota diperbarui ke tahap dan perusahaan proyek tersebut. **Edit** membuka formulir **Update Task** dengan kolom yang sama, terisi, dan hanya tombol **Save**.

![Formulir Create Task di atas daftar Tasks](media/task-create.png)

*Membuat tugas dari halaman Tasks, dengan tampilan list di belakangnya.*

- Tanggal akhir tugas harus jatuh di dalam tanggal mulai dan akhir proyeknya, tetapi hanya ketika proyek itu sendiri memiliki tanggal akhir. Proyek tanpa tanggal akhir tidak membatasi tanggal tugasnya.
- Seperti proyek, **tugas yang tanggal akhirnya sudah lewat menjadi Expired saat disimpan**, bukan otomatis seiring waktu berlalu.
- Pop-up detail menampilkan proyek, tahap, manajer, anggota, status, tanggal akhir, jam teralokasi, bilah **Timesheet Progress** (jam yang dicatat terhadap tugas dibandingkan dengan jam teralokasinya, berubah merah pada 100%), berkas, dan deskripsi. Bilah hanya muncul ketika tugas memiliki jam teralokasi. Tombol pop-up adalah **Time sheet** (untuk pengguna dengan `project.view_timesheet`), **Archive**, **Edit**, dan **Delete**, dengan panah sebelumnya dan berikutnya untuk berpindah antar tugas.

![Pop-up Task Details](media/task-details.png)

*Detail sebuah tugas, dengan panah sebelumnya dan berikutnya untuk berpindah antar tugas.*

## **Siapa dapat melakukan apa terhadap tugas**

- **Task Managers** dapat mengedit tugas dan menghapusnya. Pada formulir halaman Tasks, task manager yang bukan juga project manager tidak dapat mengubah proyek, tahap, atau daftar manajernya.
- **Task Members** dapat memperbarui tahap dan status tugas di papan proyek, tetapi tidak dapat menghapusnya.
- **Project Manager** dapat melakukan semua ini terhadap setiap tugas di bawah proyeknya, baik mereka tercantum pada tugas maupun tidak.
- Pengguna dengan `project.add_task` dapat membuat tugas di proyek mana pun, dan pengguna dengan `project.change_task` dapat mengedit tugas mana pun.
- Menghapus satu tugas memerlukan task manager, project manager, atau superuser.
