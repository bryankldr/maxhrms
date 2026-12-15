# **Settings**

Settings adalah ruang kendali MAX HRMS. Di sinilah administrator memutuskan siapa yang dapat melihat dan melakukan apa, bagaimana tanggal dan uang ditampilkan, departemen dan jabatan apa yang ada, bagaimana email keluar, cara kerja setiap modul, dan layanan luar mana yang dihubungi MAX HRMS. Ia berada di balik ikon roda gigi di bilah atas, bukan di sidebar.

Halaman-halaman ini mencakup setiap halaman menu Settings 2.4.0, dalam urutan menu di sebelah kiri. Setiap halaman menyebutkan di mana menemukannya, siapa yang dapat membukanya, apa yang dilakukan setiap field, dan apa yang terpengaruh jika diubah di tempat lain. Daftar bernomor pada tangkapan layar sesuai dengan penanda merah di atasnya. Banyak sakelar Settings menyimpan seketika Anda mengkliknya, dan beberapa formulir menyimpan saat Anda memilih nilai, sehingga baca catatan **Careful** sebelum mencoba apa pun pada perusahaan yang sedang berjalan. Beberapa halaman Settings juga milik modul dengan babnya sendiri: [bab Employee](/hr-id/functional/v2/employee) mencakup prefiks badge dan sakelar login serta edit profil, dan [bab Payroll](/hr-id/functional/v2/payroll) mencakup pengaturan payroll. Mereka disebutkan di sini hanya jika relevan.

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0 (Docker image `horilla/horilla-hr:2.4.0`). Tangkapan layar berasal dari workspace demo untuk perusahaan contoh, "Lakeside Works Inc.", dengan 35 karyawan. Kami membuka setiap halaman sebagai administrator dan sebagai orang dengan peran lebih kecil, dan membaca kode produk untuk apa yang benar-benar dilakukan setiap pengaturan. Tidak ada yang disimpan saat halaman-halaman ini ditulis: halaman dibuka, formulir dibuka atau diisi, lalu ditutup. Jika pernyataan berasal dari kode produk dan tidak dijalankan, teksnya menyebutkan "read from the product code". Catatan berlabel **After 2.4.0** berasal dari sumber 2 Desember 2026 dan tidak dijalankan; mereka mendeskripsikan perubahan yang dibuat setelah rilis 2.4.0.
:::

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [System Preferences](/hr-id/functional/v2/settings/system-preferences) | **Settings → General → System Preferences** | Default, format, aturan login dan profil, bahasa |
| [Menu Access Restrictions](/hr-id/functional/v2/settings/menu-access) | **Settings → General → Menu Access Restrictions** | Karyawan mana yang boleh menggunakan daftar fitur pendek |
| [Roles and Permissions](/hr-id/functional/v2/settings/roles-permissions) | **Settings → General → Roles and Permissions** | Peran, anggota, dan izin |
| [Audit and History](/hr-id/functional/v2/settings/audit-history) | **Settings → General → Audit & History** | Tag riwayat dan catatan yang dilacak |
| [Companies](/hr-id/functional/v2/settings/companies) | **Settings → Organization → Companies** | Perusahaan, kantor pusat, dan alamat |
| [Departments](/hr-id/functional/v2/settings/departments) | **Settings → Organization → Departments** | Departemen dan manajernya |
| [Job Positions](/hr-id/functional/v2/settings/job-positions) | **Settings → Organization → Job Positions** | Jabatan yang dikelompokkan per departemen |
| [Job Roles](/hr-id/functional/v2/settings/job-roles) | **Settings → Organization → Job Roles** | Peran yang dikelompokkan per jabatan |
| [Weekly Off Days](/hr-id/functional/v2/settings/weekly-off-days) | **Settings → Organization → Weekly Off Days** | Hari libur setiap minggu untuk seluruh perusahaan |
| [Email Servers](/hr-id/functional/v2/settings/email#email-servers) | **Settings → Email → Email Servers** | Server email keluar (SMTP) |
| [Email Templates](/hr-id/functional/v2/settings/email#email-templates) | **Settings → Email → Email Templates** | Isi email yang disimpan |
| [Email Automations](/hr-id/functional/v2/settings/email#email-automations) | **Settings → Email → Email Automations** | Aturan yang mengirim template ketika catatan berubah |
| [Candidate Portal](/hr-id/functional/v2/settings/candidate-portal) | **Settings → Recruitment → Candidate Portal** | Memungkinkan kandidat mengikuti lamaran mereka |
| [Attendance Rules](/hr-id/functional/v2/settings/module-rules#attendance-rules) | **Settings → Attendance → Attendance Rules** | Bagaimana orang mencatat kehadiran |
| [Leave Rules](/hr-id/functional/v2/settings/module-rules#leave-rules) | **Settings → Leave → Leave Rules** | Cuti kompensasi dan permintaan tanggal lampau |
| [Encashment Settings](/hr-id/functional/v2/settings/module-rules#encashment-settings) | **Settings → Payroll → Encashment Settings** | Jumlah unit dan siapa yang boleh menukar cuti |
| [Offboarding Rules](/hr-id/functional/v2/settings/module-rules#offboarding-rules) | **Settings → Offboarding → Offboarding Rules** | Permintaan pengunduran diri dan notice period |
| [Asset Rule](/hr-id/functional/v2/settings/module-rules#asset-rule) | **Settings → Assets → Asset Rule** | Denda pada pengembalian aset |
| [Color Theme](/hr-id/functional/v2/settings/color-theme) | **Settings → Appearance → Color Theme** | Warna utama aplikasi |
| [Google Drive Backup](/hr-id/functional/v2/settings/integrations#google-drive-backup) | **Settings → Integrations → Google Drive Backup** | Cadangan terjadwal ke Google Drive |
| [LinkedIn](/hr-id/functional/v2/settings/integrations#linkedin) | **Settings → Integrations → LinkedIn** | Mempublikasikan lowongan ke LinkedIn |
| [LDAP](/hr-id/functional/v2/settings/sign-in-ldap#ldap) | **Settings → Integrations → LDAP** | Pengaturan server direktori |
| [Microsoft Sign-In](/hr-id/functional/v2/settings/sign-in-ldap#microsoft-sign-in) | **Settings → Integrations → Microsoft Sign-In** | Masuk dengan akun kerja Microsoft |
| [Google Sign-In](/hr-id/functional/v2/settings/sign-in-ldap#google-sign-in) | **Settings → Integrations → Google Sign-In** | Masuk dengan akun Google Workspace |
| [Google Meet](/hr-id/functional/v2/settings/integrations#google-meet) | **Settings → Integrations → Google Meet** | Tautan Meet untuk wawancara dan rapat |
| [WhatsApp](/hr-id/functional/v2/settings/integrations#whatsapp) | **Settings → Integrations → WhatsApp** | Pesan WhatsApp Business |
| [Import Data](/hr-id/functional/v2/settings/master-data#import-data) | **Settings → Master Data → Import Data** | Membawa catatan masuk dari berkas |
| [Import History](/hr-id/functional/v2/settings/master-data#import-history) | **Settings → Master Data → Import History** | Log impor sebelumnya |
| [Firma E-Signature](/hr-id/functional/v2/settings/e-signature) | **Settings → E-Signature → Firma E-Signature** | Layanan tanda tangan elektronik (mati di sumber terbaru) |
| [Manage Tours](/hr-id/functional/v2/settings/product-tours) | **Settings → Product Tours → Manage Tours** | Tur berpemandu untuk pengguna |
| [Frequently Asked Questions](/hr-id/functional/v2/settings/faq) |  | Jawaban singkat untuk pertanyaan umum tentang Settings |

## **Membuka Settings dan berpindah-pindah**

Settings adalah tempat administrator mengubah cara MAX HRMS berperilaku untuk seluruh perusahaan: siapa yang boleh melakukan apa, bagaimana tanggal dan uang ditampilkan, departemen dan jabatan apa yang ada, dan bagaimana setiap modul bekerja. Ia tidak ada di sidebar. Ia berada di balik ikon roda gigi di bilah atas.

![Bilah atas Dashboard dengan ikon roda gigi dan pengalih perusahaan](settings/media/settings-open-gear.png)

1. Ikon roda gigi
2. Pengalih perusahaan

*Roda gigi membuka Settings. Pengalih adalah ikon gedung kecil dan hanya muncul untuk orang yang boleh mengelola perusahaan.*

### **Siapa yang melihat roda gigi**

Roda gigi hanya muncul untuk orang yang memegang setidaknya satu izin settings. Pada workspace demo kami memeriksa empat orang:

| Orang | Roda gigi di bilah atas | Pengalih perusahaan | Apa yang ditampilkan halaman Settings |
|---|---|---|---|
| Maya Chen (administrator) | Ya | Ya | Empat belas grup menu dan setiap halaman yang dideskripsikan di bab ini |
| Tom Becker (lead finance dan payroll) | Ya | Tidak | Menu singkat (System Preferences, Attendance Rules, Leave Rules, Encashment Settings, Offboarding Rules). System Preferences hanya menampilkan pengaturan Prefix dan Currency. |
| Ravi Menon, Sofia Rossi | Tidak | Tidak | Tidak ada. Jika mereka mengetik alamat `/settings/` sendiri, halaman terbuka dengan menu kosong dan hanya kartu "About" dengan versi MAX HRMS. |

Setiap halaman Settings memeriksa ulang izin orang tersebut saat terbuka. Ketika Ravi, Sofia, atau Tom mencoba alamat Companies, Departments, Job Positions, Job Roles, Weekly Off Days, Menu Access Restrictions, atau Roles and Permissions, MAX HRMS mengembalikan mereka langsung ke dashboard. Alamat Audit & History terbuka untuk ketiganya, tetapi sebagai halaman kosong dengan hanya judul. Roles and Permissions lebih ketat daripada yang lain: khusus untuk superuser, bahkan jika seseorang memiliki setiap izin lain.

### **Halaman Settings**

Klik roda gigi. MAX HRMS membuka **Settings → General → System Preferences** lebih dulu, karena `/settings/` langsung mengalihkan ke sana.

![Halaman Settings dengan bilah pemberitahuan, kotak pencarian, grup menu, dan judul halaman](settings/media/settings-overview.png)

1. Pemberitahuan perusahaan
2. Pencarian settings
3. Grup menu
4. Halaman yang terbuka

- **Grup menu (3).** Menu kiri adalah daftar grup yang terbuka satu per satu saat Anda mengklik judulnya. Administrator melihat empat belas: General, Organization, Email, Recruitment, Attendance, Leave, Payroll, Offboarding, Assets, Appearance, Integrations, Master Data, E-Signature, dan Product Tours (tiga belas di sumber terbaru, karena aplikasi E-Signature dimatikan di sana; lihat [Firma E-Signature](/hr-id/functional/v2/settings/e-signature)). Grup, dan setiap halaman di dalamnya, hanya muncul ketika orang tersebut memiliki izin yang sesuai, dan beberapa grup hanya muncul ketika modulnya terinstal. Halaman-halaman ini mencakup semuanya, dalam urutan menu.
- **Pencarian (2).** Ketik kata seperti `prefix` dan daftar pengaturan yang cocok muncul, masing-masing dengan grup dan halaman tempatnya berada (untuk "prefix" ia menampilkan *Badge ID Prefix, General › System Preferences*). Klik hasil untuk melompat ke sana.
- **Pemberitahuan perusahaan (1).** Bilah di atas halaman memberi tahu Anda perusahaan mana yang sedang Anda ubah pengaturannya. Berbunyi **Company-specific settings** dengan nama perusahaan, atau **Organisation settings** ketika "All Company" dipilih.

### **Apa yang diubah pengalih perusahaan**

Ikon gedung membuka daftar singkat: **All Company** dan satu entri untuk setiap perusahaan (Lakeside Works Inc. dicentang). Kami beralih ke All Company pada halaman Departments dan kembali lagi:

- pemberitahuan berubah dari "Company-specific settings: ... for the Lakeside Works Inc. company specifically" menjadi "Organisation settings: You are currently setting these settings for all companies";
- nama perusahaan di bagian atas sidebar kiri berubah menjadi "All Company".

Pilihan ini hidup dalam sesi Anda sendiri. Ia tidak mengubah apa pun untuk orang lain, dan diingat hanya sampai Anda keluar. Pada System Preferences ia menentukan **nilai perusahaan mana yang sedang Anda lihat dan simpan**. Dibaca dari kode produk: nilai berikut disimpan per perusahaan, sehingga Anda dapat memberi setiap perusahaan nilainya sendiri: Default Expire Days, Default Records Per Page (juga per pengguna), Prefix, Currency Symbol dan Position, Date Format, Time Format, Work Information Tracking, Tracking Fields, Default Export Access, dan Enabled Languages. Ketika All Company dipilih, penyimpanan Date Format atau Time Format ditulis ke setiap perusahaan. Restrict Login Account dan Restrict Profile Edit tidak per perusahaan: ada satu pengaturan untuk seluruh instalasi, meskipun halaman terbuka untuk satu perusahaan.

Dibaca dari kode produk: daftar pada halaman Organization (departemen, jabatan, peran jabatan, hari libur mingguan) juga mengikuti perusahaan yang dipilih. Workspace contoh hanya memiliki satu perusahaan, sehingga kami tidak dapat melihat perbedaan.

::: warning Hati-hati
Banyak sakelar dan tombol Save pada Settings mengubah pengaturan langsung yang sedang berjalan seketika Anda menggunakannya. Peran dan izin menyimpan otomatis begitu Anda mencentang kotak, dan formulir Menu Access Restrictions menyimpan seketika Anda memilih nilai. Tidak ada yang disimpan saat halaman-halaman ini ditulis; tangkapan layar menampilkan formulir dan dialog yang dibuka lalu ditutup.
:::

## **Siapa dapat melakukan apa**

| Aksi | Kebutuhan |
|---|---|
| Melihat ikon roda gigi dan menu Settings | Setidaknya satu izin settings. Pada workspace contoh administrator melihat empat belas grup, lead finance dan payroll melihat lima halaman, dan dua karyawan biasa tidak melihat apa pun |
| Membuka System Preferences | Izin untuk bagian yang Anda inginkan; orang tanpa hak penuh hanya melihat bagian yang mereka pegang (lead payroll melihat hanya Prefix dan Currency) |
| Membuka Roles and Permissions | Hanya superuser, bahkan jika seseorang memegang setiap izin lain |
| Membuka Companies, Departments, Job Positions, Job Roles, Weekly Off Days, dan Menu Access Restrictions | Izin yang sesuai; lainnya dikembalikan ke dashboard mereka |
| Membuka Audit & History | Siapa pun yang masuk mencapai halaman ini, tetapi tanpa izin ia adalah halaman kosong |
| Mengubah atau mengaktifkan integrasi | Izin yang sesuai (halaman integrasi memeriksa izin yang berbeda; lihat setiap halaman) |
| Mengalihkan perusahaan yang sedang Anda siapkan | Pengalih perusahaan, yang hanya ditampilkan untuk orang yang boleh mengelola perusahaan; pilihan berlaku untuk sesi Anda |
