# **Employee Objectives**

**Employee Objectives** adalah tempat tujuan (goal) dibuat, diberikan kepada orang, dan dilacak. Buka melalui **Performance → Employee Objectives**.

Buka **Performance → Employee Objectives**.

![Daftar All Objectives dengan tab, toolbar, tabel, avatar penerima tugas, dan aksi baris](media/objectives-all.png)

1. Dua tab
2. Cari, filter, dan Create
3. Tabelnya
4. Penerima tugasnya
5. Aksi pada baris

- **My Objectives** mencantumkan objective di mana Anda menjadi penerima tugas.
- **All Objectives** mencantumkan setiap objective, beserta manajer, key result, penerima tugas, durasi, dan deskripsinya. Reporting manager dan orang dengan izin melihat tab ini. Karyawan biasa tidak.

**Objective** di sini adalah tujuan bersama. Pekerjaan yang dilakukan setiap orang terhadapnya ada di salinan miliknya sendiri, dijelaskan di bawah. Aksi pada baris di All Objectives adalah **+** (menambahkan penerima tugas), arsipkan, edit, dan hapus.

## **Membuat objective**

Klik **Create**. Jendelanya berjudul "Create Employee Objective", meskipun Anda sedang membuat objective bersama.

![Formulir buat objective dengan judul, manajer, durasi, key result, deskripsi, dan tiga saklar](media/objective-create-form.png)

1. Title
2. Managers
3. Duration unit dan Duration
4. Key Result
5. Description
6. Saklar-saklarnya
7. Save

- **Title**, **Managers**, **Key Result**, dan **Description** wajib diisi. Managers adalah orang-orang yang dapat mengikuti dan memperbarui objective.
- **Duration** adalah angka plus satuan (Days, Months, atau Years). Ia menetapkan berapa lama setiap penerima tugas punya waktu, dihitung dari tanggal mulainya.
- **Key Result** mengambil satu atau lebih key result dari katalog. Ini menjadi key result yang menjadi milik setiap penerima tugas di awal. Anda juga dapat membuat key result baru dari bidang ini.
- **Add assignees** memungkinkan Anda memilih orang langsung. **Archive** menyembunyikan objective.
- **Self Employee Progress Update** aktif secara default. Ia menentukan apakah karyawan boleh memperbarui key result mereka sendiri di halaman. Lihat catatan di bawah [Progress and status](/hr-id/functional/v2/performance/objectives#progress-and-status).

## **Menambahkan penerima tugas**

Klik **+** pada sebuah baris.

![Jendela Add assignees dengan pemilih orang dan tanggal mulai](media/objective-add-assignees.png)

1. Assignees
2. Start date
3. Save

Pilih satu atau lebih karyawan dan tanggal mulai, lalu **Save**. Untuk setiap orang, MAX HRMS:

1. Menambahkan mereka ke objective.
2. Membuat salinan objective milik mereka sendiri, dengan status dan kemajuan tersendiri. Tanggal akhirnya adalah tanggal mulai ditambah durasi objective.
3. Menyalin key result objective kepada mereka, masing-masing dengan targetnya dan tanggal akhir berupa tanggal mulai ditambah durasi key result-nya sendiri.
4. Mengirim notifikasi, "You got an OKR!" (dibaca dari kode produk).

Pemilih hanya menawarkan orang yang belum ditugaskan. Permintaan buatan tangan yang menyebut orang yang sudah ditugaskan berakhir dengan error server (kami melihat ini saat mencoba).

## **Halaman detail objective**

Klik nama sebuah objective untuk membuka halaman detailnya.

![Halaman detail untuk Launch the new Customer Portal dengan enam penerima tugas, masing-masing dengan bilah kemajuan dan status](media/objective-detail.png)

1. Headernya
2. Edit dan Create
3. Durasi dan manajer
4. Bilah kemajuan satu penerima tugas
5. Menu status
6. Ikon pada baris

Setiap penerima tugas memiliki baris dengan bilah kemajuan, persentase, dan menu **status**: Not Started, On Track, Behind, At Risk, atau Closed. Ikon pada baris adalah:

- **mata**, yang membuka jendela detail,
- **panah jam**, yang membuka laci aktivitas,
- **+**, yang menambahkan key result untuk orang tersebut,
- **tiga titik**, yang mengedit, mengarsipkan, atau menghapus salinannya,
- **panah**, yang membuka key result mereka.

Breadcrumb di bagian atas halaman ini dapat menampilkan nama objective yang berbeda. Pada workspace demo, halaman untuk "Deliver a record Q4 in sales" menampilkan "Launch the new Customer Portal | Emily Car..." di breadcrumb, sementara judul halaman sudah benar. Abaikan breadcrumb tersebut.

![Baris penerima tugas yang dibuka untuk menampilkan tiga key result dengan nilai saat ini dan status](media/objective-detail-expanded.png)

1. Penerima tugasnya
2. Nilai saat ini yang dapat diedit
3. Status setiap key result
4. Ikon-ikonnya

Membuka sebuah baris menampilkan setiap key result dengan **Start Value**, **Current Value**, **Target Value**, **Progress Percentage**, tanggal-tanggal, dan **status**-nya. Nilai saat ini adalah kotak yang dapat Anda ubah langsung.

![Jendela detail untuk satu penerima tugas](media/objective-employee-details.png)

1. Detail objective-nya
2. Statusnya
3. Edit, Archive, dan Delete

**Laci aktivitas** menyimpan riwayat dan kotak komentar.

![Laci aktivitas dengan kotak komentar dan riwayat perubahan status serta nilai](media/objective-activity.png)

1. Judul Activities
2. Add Comments
3. Riwayatnya

Setiap perubahan pada status, nilai kemajuan, atau nilai saat ini ditulis ke riwayat dengan tanggal dan waktu. Komentar dibatasi pada objective penerima tugas tertentu.

## **Progress dan status**

- **Kemajuan (progress)** key result adalah **nilai saat ini dibagi targetnya**, dalam persentase. Jadi 8 dari target 12 (key result "Close open critical bugs" pada data kami) adalah 66%. Nilai awal tidak dihitung.
- Kemajuan objective adalah **rata-rata kemajuan key result-nya**, dengan masing-masing dibatasi maksimal 100% agar satu key result tidak dapat mengangkat sisanya. Anda tidak pernah mengetik kemajuan objective; ia mengikuti key result-nya.
- Jika Anda mengatur nilai saat ini key result **sama dengan targetnya**, statusnya menjadi **Closed** secara otomatis. Nilai **di atas** target ditolak dengan pesan "Current value is greater than target value".
- Status objective **tidak** diatur secara otomatis. Seseorang mengubahnya dengan menu.

Siapa yang dapat mengubah nilai key result adalah: seseorang dengan izin *change employee key result*, karyawan yang ditugaskan, atau reporting manager karyawan tersebut (dibaca dari kode produk). Saklar **Self Employee Progress Update** hanya menyembunyikan kotak input di halaman. Kami mematikannya dan mengirim permintaan secara manual sebagai karyawan, dan nilai tersebut tetap tersimpan. Jangan mengandalkan saklar ini sebagai kunci.

## **Objective template**

Versi lama memiliki tab **Objective Templates** di Configuration. Pada 2.4.0, halamannya masih ada di `/pms/objective-template-list-view/`, tetapi tidak ada menu atau tombol yang menautinya.

![Halaman Objective Templates](media/objective-templates-page.png)

1. Judul halamannya
2. Cari, filter, dan Create
3. Tabelnya

Halaman ini dideskripsikan sebagai "reusable objective templates", namun ia mencantumkan setiap objective (delapan pada workspace kami), bukan hanya yang ditandai sebagai template. Yang ditandai sebagai template, "Quarterly team goal template", tidak memiliki penerima tugas dan tidak muncul di All Objectives, yang mencantumkan tujuh lainnya. Menandai objective sebagai template hanya membuatnya tidak muncul di daftar My Objectives dan All Objectives.
