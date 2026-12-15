# **Kinerja**

Modul Performance adalah tempat perusahaan menetapkan target dan memeriksa bagaimana progresnya. Modul ini mencakup empat hal: **objectives** dengan **key results** yang dapat diukur (sering disebut OKR), **feedback 360°** dari rekan kerja, **meetings** dengan notulen, dan **bonus points** untuk pekerjaan yang baik. Sebuah dashboard mengumpulkan angkanya. Buka dari **Performance** di sidebar.

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0. Tangkapan layar berasal dari perusahaan demo, "Lakeside Works Inc.", dengan 35 karyawan. Kami melihatnya sebagai administrator, sebagai manajer atasan, dan sebagai karyawan biasa. Beberapa perilaku, seperti aturan bonus otomatis, pekerjaan feedback berulang, dan apa yang diizinkan permintaan buat serta tambah-assignee, diuji sebelumnya pada salinan uji produk dan tidak dicoba lagi pada demo, karena akan mengubah data bersama. Jika sesuatu dibaca dari kode produk tetapi tidak dijalankan, teksnya menyebutkan hal itu.
:::

## **Apa yang baru di 2.4.0**

Jika Anda menggunakan versi lama, berikut perubahan yang akan Anda perhatikan lebih dulu.

- **Item sidebar kini "Employee Objectives"**, dan dua tabnya adalah **My Objectives** dan **All Objectives**.
- **Dashboard yang dibangun ulang** dengan tombol periode, empat tile ringkasan, tiga donut status, Department Performance, OKR Progress Overview, Top Performers, dan Upcoming Meetings. Daftar At Risk, garis Progress Trend, dan bar Feedback Completion yang lama dihapus.
- **Objective Templates tidak lagi menjadi tab di Configuration.** Halamannya masih ada, tetapi tidak ada yang menautkannya (lihat [Employee Objectives](/hr-id/functional/v2/performance/objectives)).
- **Siklus berikutnya dari feedback berulang kini dibuat otomatis** oleh pekerjaan harian. Panduan lama menyebut tidak ada yang melakukan ini. Siklus baru tidak menyalin daftar reviewer (lihat [360 Feedback](/hr-id/functional/v2/performance/feedback)).
- **Configuration memiliki tiga tab:** Question Templates, Review Periods, dan Bonus Point Settings.
- **Tab Performance pada profil karyawan** dengan Feedback dan Key Results (lihat [The Performance tab on a profile](/hr-id/functional/v2/performance/profile-tab)).

## **Bagaimana modul ini tersusun**

Buka **Performance** di sidebar. Submenu-nya adalah:

| Submenu | Untuk apa | Siapa yang melihatnya |
|---|---|---|
| Dashboard | Tile ringkasan dan grafik | Orang dengan *view employee objective* |
| Employee Objectives | Objective dan siapa yang mengerjakannya | Semua orang (My Objectives); manajer juga mendapatkan All Objectives |
| Key Results | Katalog key results | Orang dengan *view key result* |
| 360 Feedback | Siklus feedback dan feedback anonim | Semua orang |
| Meetings | Rapat dan notulennya | Semua orang |
| Bonus Points | Poin yang diberikan kepada karyawan | Semua orang dapat membukanya |
| Configuration | Template pertanyaan, periode review, aturan poin bonus | Orang dengan izin terkait, atau manajer atasan |

Beberapa istilah dipakai di seluruh modul:

- **Objective** adalah target, misalnya "Launch the new Customer Portal".
- **Key result** adalah bagian terukur dari target, misalnya "Cut p95 page load time to under 2 seconds".
- **Assignee** adalah karyawan yang mengerjakan objective. Setiap assignee mendapatkan salinannya sendiri, dengan progres dan statusnya sendiri.
- **Feedback cycle** adalah satu putaran feedback 360 tentang satu karyawan.

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [Performance Dashboard](/hr-id/functional/v2/performance/dashboard) | **Performance → Dashboard** | Tile ringkasan, grafik status, top performers, dan rapat yang akan datang |
| [Employee Objectives](/hr-id/functional/v2/performance/objectives) | **Performance → Employee Objectives** | Objective, assignee, progres, dan status |
| [Key Results](/hr-id/functional/v2/performance/key-results) | **Performance → Key Results** | Katalog hasil terukur |
| [360 Feedback](/hr-id/functional/v2/performance/feedback) | **Performance → 360 Feedback** | Siklus feedback, menjawab, siklus berulang, dan feedback anonim |
| [Meetings](/hr-id/functional/v2/performance/meetings) | **Performance → Meetings** | Rapat dan notulennya |
| [Bonus Points](/hr-id/functional/v2/performance/bonus-points) | **Performance → Bonus Points** | Poin yang diberikan kepada karyawan, manual atau aturan |
| [Performance Configuration](/hr-id/functional/v2/performance/configuration) | **Performance → Configuration** | Template pertanyaan, periode review, dan aturan poin bonus |
| [The Performance Tab on a Profile](/hr-id/functional/v2/performance/profile-tab) | **Employee → Employees → nama → Performance** | Feedback dan key results satu karyawan |
| [What an Employee Sees](/hr-id/functional/v2/performance/employee-view) | **Performance (sebagai karyawan biasa)** | Modul yang lebih kecil yang didapat karyawan biasa |
| [Frequently Asked Questions](/hr-id/functional/v2/performance/faq) | | Jawaban singkat untuk pertanyaan umum tentang kinerja |

## **Siapa dapat melakukan apa**

| Aksi | Kebutuhan |
|---|---|
| Membuka Dashboard | *View employee objective* |
| Melihat All Objectives | Manajer atasan atau izin |
| Membuat objective | Setiap pengguna yang masuk (dikonfirmasi dengan karyawan biasa) |
| Menambah assignee ke objective | Tombol muncul untuk orang dengan *add employee objective* dan manajer objective; permintaan itu sendiri tidak memeriksa |
| Mengedit atau menghapus objective | Tombol muncul untuk orang dengan *change objective*. Permintaan itu sendiri menerima izin yang sesuai atau manajer atasan mana pun (dibaca dari kode produk) |
| Mengubah status objective | *Change employee objective*, assignee, atau manajer atasan assignee. Karyawan lain tidak dapat (kami mencoba) |
| Mengubah nilai saat ini key result | *Change employee key result*, assignee, atau manajer atasannya |
| Membuka Key Results | *View key result* |
| Membuat siklus feedback | *Add feedback*, atau menjadi manajer atasan |
| Menghapus siklus feedback | *Delete feedback* |
| Menjawab siklus feedback | Dinamai sebagai reviewer padanya |
| Membuat feedback anonim | Setiap pengguna yang masuk |
| Menambah notulen rapat | *Change meetings*, atau menjadi manajer rapat tersebut |
| Membuat atau menghapus bonus points | Izin bonus point yang sesuai |
| Membuka Configuration | Izin terkait, atau menjadi manajer atasan |
