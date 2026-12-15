# **Karyawan**

Modul Employee adalah catatan utama semua orang di perusahaan. Modul ini menyimpan detail setiap orang, informasi kerja dan bank mereka, siapa atasan mereka, shift dan jenis kerja yang mereka ikuti, serta kebijakan dan catatan disiplin yang berlaku bagi mereka. Hampir semua modul lain (Leave, Attendance, Payroll, Recruitment, dan lainnya) membaca darinya. Buka dari **Employee** di sidebar.

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0. Tangkapan layar berasal dari perusahaan demo, "Lakeside Works Inc.", dengan 35 karyawan, sehingga nama, angka, dan tanggal yang Anda lihat milik perusahaan contoh tersebut. Pernyataan perilaku pertama diuji pada salinan lokal sebelumnya, dan setiap layar kemudian diambil ulang pada workspace demo pada 2 Desember 2026. Satu pengecualian, jendela Can't Archive, dijelaskan di tempat kemunculannya. Bagian bertanda "After 2.4.0" dibaca dari sumber produk tanggal 2 Desember 2026 dan belum dijalankan pada demo. Jika sesuatu dibaca dari kode produk tetapi tidak dijalankan, teksnya menyebutkan hal itu.
:::

## **Apa yang baru di 2.4.0**

Jika Anda menggunakan versi lama, berikut perubahan yang akan Anda perhatikan lebih dulu.

- **Employee Dashboard baru** menampilkan permintaan tertunda, grafik distribusi, penerimaan versus keluar, dan dokumen yang akan kedaluwarsa.
- **Kata sandi bersifat acak.** Karyawan baru mendapat kata sandi acak, bukan nomor teleponnya. Administrator dapat mengirim email undangan agar orang tersebut mengatur kata sandi sendiri, atau mereset kata sandi dan menyalin yang baru sekali.
- **Impor memiliki wizard sendiri.** Karyawan diimpor melalui **Settings → Master Data → Import Data**, dengan mode *Create New*, *Update Existing*, dan *Create or Update*.
- **Perubahan informasi kerja menanyakan "Why this change?"** dan dicatat di tab **History** profil. Field mana yang dilacak adalah pengaturan.
- **Salary pada formulir informasi kerja bersifat read-only.** Ia berasal dari kontrak karyawan.
- **Tab History mencakup setiap model**, dengan filter untuk model dan tanggal.
- **Tab Penalty** mencantumkan penalti untuk keterlambatan, pulang awal, dan cuti (ditambahkan di 2.3.0).
- **Tab FAQ** berada di samping Policies dalam Policies and Discipline.
- **Disciplinary Action Types pindah ke Configuration.**
- **Karyawan terarsip menampilkan pita sudut** pada profilnya.
- **Catatan diperiksa per karyawan.** Manajer hanya dapat bertindak pada orang yang mereka kelola kecuali mereka memegang izin yang sesuai (perubahan keamanan 2.3.0).

## **Bagaimana modul ini tersusun**

Buka **Employee** di sidebar. Submenu-nya adalah:

| Submenu | Untuk apa | Siapa yang melihatnya |
|---|---|---|
| Dashboard | Grafik jumlah karyawan dan permintaan tertunda | Orang dengan izin *view employee*, dan manajer atasan |
| Employees | Daftar karyawan | Manajer atasan, izin *view employee*, atau aturan accessible-employee |
| Organization Chart | Pohon pelaporan | Semua orang |
| Requests | Permintaan shift, jenis kerja, dan dokumen | Semua orang |
| Work Schedules | Shift rotasi, jenis kerja rotasi, dan roster | Izin *view* untuk item tersebut, atau manajer atasan |
| Policies & Discipline | Kebijakan, FAQ, tindakan disiplin, dan penalti | Semua orang (konten difilter) |
| Configuration | Shift, jenis kerja, tipe karyawan, tag, tipe tindakan | Siapa pun yang boleh melihat setidaknya salah satu |

Beberapa istilah dipakai di seluruh modul:

- **Badge ID** adalah kode unik karyawan, misalnya LW-0007.
- **Work information** adalah sisi pekerjaan dari catatan: departemen, jabatan, shift, manajer atasan, dan sebagainya.
- **Reporting manager** adalah orang yang menjadi atasan karyawan. Organization chart digambar dari satu field ini.

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [Employee Dashboard](/hr-id/functional/v2/employee/dashboard) | **Employee → Dashboard** | Penghitung permintaan, grafik distribusi, karyawan baru, dan dokumen kedaluwarsa |
| [Employees](/hr-id/functional/v2/employee/employees) | **Employee → Employees** | Daftar karyawan, membuat, mengimpor, mengekspor, dan mengarsipkan |
| [Employee Profile](/hr-id/functional/v2/employee/employee-profile) | **Employee → Employees → nama** | Catatan satu orang, menu Actions-nya, dan tab-tabnya |
| [Organization Chart](/hr-id/functional/v2/employee/organization-chart) | **Employee → Organization Chart** | Pohon pelaporan |
| [Requests](/hr-id/functional/v2/employee/requests) | **Employee → Requests** | Permintaan shift, jenis kerja, dan dokumen |
| [Work Schedules](/hr-id/functional/v2/employee/work-schedules) | **Employee → Work Schedules** | Shift rotasi, jenis kerja rotasi, dan Shift Roster |
| [Policies and Discipline](/hr-id/functional/v2/employee/policies-discipline) | **Employee → Policies & Discipline** | Kebijakan, FAQ, tindakan disiplin, dan penalti |
| [Employee Configuration](/hr-id/functional/v2/employee/configuration) | **Employee → Configuration** | Shift, jenis kerja, tipe karyawan, tag, field tambahan, dan tipe tindakan |
| [My Dashboard](/hr-id/functional/v2/employee/my-dashboard) | **Dashboard → My Dashboard** | Dipindahkan: halaman pribadi kini bagian dari bab Dashboard |
| [Frequently Asked Questions](/hr-id/functional/v2/employee/faq) | | Jawaban singkat untuk pertanyaan umum tentang karyawan |

## **Hal yang terjadi otomatis**

- **Login dan undangan:** membuat karyawan membuat login mereka dan mengirim email undangan.
- **Experience:** pekerjaan terjadwal menghitung ulang pengalaman kerja setiap karyawan aktif.
- **Blokir disiplin:** pekerjaan terjadwal memblokir dan memulihkan login untuk penangguhan dan pemecatan.
- **Jenis kerja rotasi:** pekerjaan terjadwal mengganti orang ketika tanggal pergantian berikutnya tiba.
- **Shift rotasi dan roster (setelah 2.4.0):** pekerjaan yang berjalan setiap malam pukul 00:10 memperpanjang setiap rotasi 60 hari ke depan, memulai permintaan shift permanen yang jatuh tempo, dan memberi tahu setiap karyawan yang shiftnya berubah hari ini. Pekerjaan lama yang mengganti shift setiap empat jam dimatikan di sumber terbaru.
- **Notifikasi:** karyawan diberi tahu ketika tindakan disiplin diambil terhadap mereka, dan manajer ketika permintaan memerlukan persetujuan.

Pekerjaan-pekerjaan ini memerlukan proses scheduler MAX HRMS berjalan.

## **Siapa dapat melakukan apa**

Sebagian besar aksi diizinkan baik oleh izin maupun dengan menjadi manajer yang tepat.

| Aksi | Kebutuhan |
|---|---|
| Melihat daftar karyawan | *View employee*, atau menjadi manajer atasan |
| Membuat karyawan | *Add employee* |
| Mengedit karyawan, mengirim email, mereset kata sandi, mengimpor | *Change employee*, atau menjadi manajer atasannya (informasi kerja memerlukan izin bahkan untuk catatan Anda sendiri) |
| Mengarsipkan atau membatalkan arsip, menghapus | *Delete employee* |
| Melihat Groups & Permissions | Karyawan, manajer atasannya, atau superuser |
| Mengubah Groups & Permissions | Hanya superuser |
| Melihat tab Note | Bukan karyawan itu sendiri (kecuali superuser) |
| Memblokir atau membuka blokir akun | *Change employee*, dan *Restrict Login Account* aktif |
| Melihat kebijakan | *View policy* melihat semua. Lainnya melihat kebijakan bertanda *Publish to all*. |
| Membuka perencana roster untuk semua orang | *View roster* (setelah 2.4.0; tanpa itu Anda melihat bawahan Anda sendiri) |
| Merencanakan roster untuk orang lain, dan mempublikasikannya | *Change roster* |
| Mengimpor berkas roster | *Add roster* (setelah 2.4.0) |
| Menyetujui permintaan shift dan jenis kerja | Manajer atasan, atau izin *approve* |
| Melihat Configuration | Izin *view* untuk setidaknya salah satu itemnya |
