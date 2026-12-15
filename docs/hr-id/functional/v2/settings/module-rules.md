# **Attendance, Leave, Payroll, Offboarding, dan Asset Rules**

Kelima halaman ini adalah daftar singkat sakelar dan angka. Masing-masing termasuk modulnya sendiri, dan masing-masing mengubah cara modul itu bekerja. Mereka berada di grup terpisah pada menu Settings: **Attendance → Attendance Rules**, **Leave → Leave Rules**, **Payroll → Encashment Settings**, **Offboarding → Offboarding Rules**, dan **Assets → Asset Rule**.

## **Apa yang dimiliki kelima halaman ini secara bersama**

Kelima halaman ini adalah daftar singkat sakelar dan angka. Masing-masing termasuk modulnya sendiri, dan masing-masing mengubah cara modul itu bekerja. Mereka berada di grup terpisah pada menu Settings: **Attendance → Attendance Rules**, **Leave → Leave Rules**, **Payroll → Encashment Settings**, **Offboarding → Offboarding Rules**, dan **Assets → Asset Rule**.

Hal yang berlaku untuk kelimanya:

- **Sakelar langsung tersimpan.** Satu klik pada sakelar langsung menulis pengaturan dan menampilkan pesan singkat. Tidak ada tombol Save untuknya. Kami hanya melihat halaman-halamannya dan tidak pernah mengklik sakelar.
- **Pengaturan mengikuti company switcher.** Banner merah di atas menyatakan "Company-specific settings: You are currently setting these settings for Lakeside Works Inc. company specifically." Pilih perusahaan lain, atau **All companies**, pada bilah atas untuk mengedit milik mereka. Encashment Settings adalah pengecualian: ia satu record untuk seluruh instalasi (dibaca dari kode produk).
- **Halaman hanya menampilkan bagian yang boleh Anda ubah.** Halaman Attendance, Encashment, Offboarding, dan Asset terbuka untuk siapa pun yang masuk, tetapi setiap blok disembunyikan kecuali Anda memegang izinnya. Kami memeriksa tiga akun:
  - **Maya (administrator)** melihat setiap blok.
  - **Tom** memiliki ikon Settings dengan lima entri menu: System Preferences, Attendance Rules, Leave Rules, Encashment Settings, dan Offboarding Rules. Attendance Rules hanya menampilkan blok Check In/Check Out, Leave Rules hanya blok Compensatory Leave, dan Offboarding Rules hanya Notice Period. Tidak ada entri Asset Rule untuknya.
  - **Ravi dan Sofia** tidak memiliki ikon Settings dan menu kosong. Jika mereka mengetik alamat Attendance Rules, Encashment Settings, Offboarding Rules, atau Asset Rule, mereka mendapat halaman kosong dengan hanya judul dan tanpa blok. Alamat Leave Rules mengarahkan mereka ke dashboard.

## **Attendance Rules**

Buka **Settings → Attendance → Attendance Rules** (`/attendance/attendance-rule-view/`). Halaman ini mengumpulkan sakelar yang menentukan bagaimana orang mencatat kehadiran. Biarkan sakelar saja kecuali Anda tahu apa yang diubahnya.

![Halaman Attendance Rules dengan lima blok](media/settings-attendance-rules.png)

1. Grup Attendance
2. Check In/Check Out
3. Time Runner
4. Track Late Arrival & Early Departure
5. IP Restriction

| Blok dan sakelar | Apa yang diubahnya |
|---|---|
| **Check In/Check Out**: *Enable Check In/Check Out* (aktif secara bawaan) | Menampilkan atau menyembunyikan tombol Check-In/Check-Out di bilah atas serta mengizinkan atau memblokir absen dari browser. Absen yang datang dari perangkat biometrik tidak terpengaruh (dibaca dari kode produk). |
| **Time Runner**: *At-Work Tracker* (aktif secara bawaan) | Menampilkan jam kerja sejauh ini hari ini, secara langsung, di dalam tombol Check-In. |
| **Track Late Arrival & Early Departure** (aktif secara bawaan) | Ketika aktif, absen setelah jam mulai shift (melebihi toleransi) mencatat keterlambatan, dan absen sebelum jam selesai shift mencatat pulang lebih awal. Halaman *Late Arrival & Early Departure* muncul di menu Attendance. Ketika nonaktif, tidak ada record baru yang dibuat dan entri menu itu hilang. Record lama tetap ada (dibaca dari kode produk). |
| **IP Restriction**: *IP Login Restriction* (nonaktif secara bawaan) | Ketika aktif, absen hanya diterima dari alamat IP atau rentang jaringan yang Anda cantumkan. Daftar dengan tombol tambah muncul di bawah sakelar (dibaca dari kode produk, karena sakelar nonaktif di contoh). Absen perangkat biometrik dikecualikan. |

::: warning Jangan aktifkan IP Login Restriction dengan daftar kosong
Produk memperlakukan "pembatasan aktif, tidak ada yang tercantum" sebagai "tidak ada yang diizinkan", sehingga setiap absen dari browser ditolak dengan "Check-In Restricted: Your current network is not authorized" (dibaca dari kode produk; kami tidak mencobanya). Formulir Allowed IP menerima satu atau lebih alamat atau prefiks jaringan (misalnya `203.0.113.0/24`) dan memeriksa bahwa mereka valid.
:::

![Paruh bawah halaman Attendance Rules: biometrik, deteksi wajah, dan geofencing](media/settings-attendance-rules-geofencing.png)

1. Biometric Attendance
2. Face Detection
3. Geofencing

| Blok | Apa yang diubahnya |
|---|---|
| **Biometric Attendance**: *Activate Biometric Attendance* | Menambahkan submenu **Biometric Devices** ke Attendance, tempat Anda menghubungkan perangkat. Aktif di contoh. |
| **Face Detection**: *Enable Face Detection* | Memungkinkan karyawan mencatat kehadiran dengan deteksi wajah. Nonaktif di contoh. |
| **Geofencing** | Menggambar lingkaran di sekitar tempat kerja Anda. **Latitude** dan **Longitude** adalah pusatnya, **Radius In Meters** adalah ukurannya (contoh memiliki 41.8925, -87.6362, dan 150 m), dan **Start** mengaktifkan pemeriksaannya. Tekan **Save** untuk menyimpan nilainya. |

Dengan **Start** aktif, absen dari browser atau aplikasi seluler harus berasal dari dalam lingkaran. Di luarnya, MAX HRMS menyatakan "Check-In Restricted: You are outside the permitted work location". Jika browser tidak membagikan lokasinya, absen juga ditolak dengan "Could not verify your location. Please allow location access and try again." Pagar yang diatur untuk satu perusahaan menimpa yang tanpa perusahaan, bahkan ketika pagar perusahaan itu dimatikan (dibaca dari kode produk). Menyimpan pagar mencari koordinatnya di layanan publik Nominatim OpenStreetMap, sehingga server memerlukan akses internet, dan pencarian yang gagal menampilkan "Geolocation error" (juga dibaca dari kode produk). Sakelar Start nonaktif di contoh, jadi tidak ada yang ditegakkan di sana.

Blok Biometric, Face Detection, dan Geofencing hanya tampil ketika add-on tersebut terpasang, yang memang terpasang di workspace.

## **Leave Rules**

Buka **Settings → Leave → Leave Rules** (`/leave/leave-rules-view/`). Halaman terbuka bagi orang dengan izin *view leave general setting*. Blok Compensatory Leave juga memerlukan modul Attendance dan izin *view attendance validation condition*, dan blok Past Leave Restriction memerlukan izin *add restrict leave* (dibaca dari kode produk).

![Halaman Leave Rules](media/settings-leave-rules.png)

1. Grup Leave
2. Sakelar Compensatory Leave Request
3. Kartu Compensatory Leave Type
4. Past Leave Restriction

- **Compensatory Leave Request** (aktif secara bawaan) mengaktifkan atau menonaktifkan fitur cuti kompensasi. Ketika aktif, halaman **Compensatory Leave Requests** tampil di menu Leave, sehingga orang dapat meminta cuti sebagai imbalan kerja tambahan. Ketika nonaktif, halaman itu hilang dan jenis cuti kompensasi disembunyikan dari daftar jenis cuti (dibaca dari kode produk). Sakelar tersimpan seketika dan memuat ulang halaman. Setelah 2.4.0 sakelar juga mengendalikan dua tempat lagi (dibaca dari sumber 2 Desember 2026): jendela **Assign Leave** menawarkan jenis cuti kompensasi hanya selama sakelar aktif, dan kartu kompensasi pada dashboard Leave hanya tampil selama ia aktif.
- **Compensatory Leave Type** muncul di bawah sakelar hanya ketika aktif. Ia adalah satu-satunya jenis cuti yang menerima pengajuan kompensasi yang disetujui. Contoh menampilkan *Comp Time*, Payment: Paid, Total Days: 100000.0. Klik kartu untuk membuka detailnya. Menu di sana memerlukan izin *change leave type* atau *delete leave type*. Jika belum ada jenis cuti kompensasi, MAX HRMS membuat satu bernama "Compensatory Leave Type" ketika administrator membuka halaman ini (dibaca dari kode produk).
- **Restricts Past Date Leave Request Creation** memblokir pengajuan cuti yang dimulai sebelum hari ini. Teks bantuan menyatakan "only admins and managers can create leave requests for the past dates". Kode produk lebih ketat daripada teks itu: satu-satunya orang yang dikecualikan adalah superuser (administrator). Manajer dan petugas HR yang bukan superuser juga dihentikan, dengan pesan "Requests cannot be made for past dates." Pemeriksaan menggunakan perusahaan karyawan itu sendiri (dibaca dari kode produk; kami tidak mengajukan permohonan cuti). Ia aktif di contoh. Jika tidak ada pengaturan untuk suatu perusahaan, membuka halaman ini membuat satu yang **aktif**. Jangan bingung dengan **Restricted Leave Periods**, daftar berbeda di menu Leave yang memblokir tanggal tertentu untuk semua orang.

## **Encashment Settings**

Buka **Settings → Payroll → Encashment Settings** (`/settings/encashment-settings-view/`). Halaman ini mengatur berapa nilai uang satu poin bonus atau satu hari cuti ketika karyawan menukarnya, dan siapa yang boleh menukar cuti. Halaman memerlukan modul Payroll. Blok-bloknya tampil bagi orang dengan izin *change encashment settings*, dan menyimpan jumlah unit memerlukan izin *add* (dibaca dari kode produk).

![Halaman Encashment Settings](media/settings-encashment-settings.png)

1. Grup Payroll
2. Encashment Redeem Condition
3. Leave Encashment Eligibility

- **Bonus Unit** adalah jumlah yang dikreditkan untuk setiap poin bonus yang ditukar. Contoh menggunakan 20. Bilangan bulat, bawaan 1.
- **Leave Unit** adalah jumlah yang dikreditkan untuk setiap hari cuti yang ditukar. Contoh menggunakan 245. Bilangan bulat. Kedua kotak berbagi satu tombol **Save**.
- MAX HRMS mengalikan: poin yang ditukar dikali Bonus Unit, dan hari cuti yang ditukar (hari tersedia plus hari dibawa ke depan) dikali Leave Unit. Hasilnya menjadi jumlah pada permohonan reimbursement ketika diajukan (dibaca dari kode produk). Angka-angka ini tidak memiliki mata uang sendiri. Mereka menggunakan mata uang penggajian Anda. Jumlah dihitung selagi permohonan masih dalam keadaan *Requested*, sehingga perubahan unit tidak mengubah permohonan yang sudah disetujui atau ditolak.
- **Enable Leave Encashment** (aktif) menampilkan atau menyembunyikan bagian *Leave Encashments* untuk karyawan di bawah **Payroll → Reimbursements & Encashments**. Sakelar tersimpan seketika.
- **Apply to all employees** (aktif) membiarkan semua orang menggunakan penukaran cuti. Matikan dan tiga kotak pilihan muncul, **Employees**, **Department**, dan **Job Position**, dengan tombol **Save** sendiri. Penukaran cuti kemudian dibatasi pada karyawan tersebut plus semua orang di departemen dan posisi pekerjaan yang dipilih. Kami hanya melihat sakelar dalam keadaan aktif, jadi tiga kotak itu dibaca dari kode produk.

::: warning Jangan biarkan daftar terbatas kosong
Dengan *Enable Leave Encashment* aktif, *Apply to all employees* nonaktif, dan tidak ada yang dipilih, bagian Leave Encashments disembunyikan untuk semua orang, termasuk administrator, sampai Anda memilih kepada siapa ia berlaku (dibaca dari kode produk).
:::

## **Offboarding Rules**

Buka **Settings → Offboarding → Offboarding Rules** (`/offboarding/offboarding-rules-view/`).

![Halaman Offboarding Rules](media/settings-offboarding-rules.png)

1. Grup Offboarding
2. Resignation Request
3. Notice Period

- **Allow Resignation Request** (aktif di contoh, nonaktif secara bawaan) membiarkan karyawan biasa menyerahkan pengunduran diri sendiri ("By enabling this normal users can request for their resignation progress"). Ketika aktif, halaman **Resignation Letters** tampil di menu Offboarding bagi orang dengan izin *view resignation letter*, karyawan dapat membuat permohonan, dan dashboard Offboarding menampilkan grafik *Resignation Status*. Ketika nonaktif, hanya administrator (superuser) yang masih dapat membuat surat pengunduran diri, dan semua orang lain diberi tahu "Feature is not enabled on the settings" (dibaca dari kode produk). Sakelar memerlukan izin *change offboarding general setting* dan tersimpan seketika.
- **Default Notice Period** adalah jumlah hari antara pengunduran diri dan hari kerja terakhir. Contoh menggunakan 30. Ketik bilangan bulat hari (0 atau lebih) dan tekan **Save Changes**. Ketika seseorang ditambahkan ke tahap keluar, MAX HRMS mengisi *Notice period ends* dengan hari ini ditambah hari-hari tersebut. Jika orang tersebut memiliki kontrak aktif, masa pemberitahuan dalam kontrak itu yang digunakan untuknya (dibaca dari kode produk). Blok ini hanya tampil bagi orang yang memegang izin Payroll *change payroll general setting*, itulah sebabnya Tom melihat blok ini dan bukan sakelar di atasnya.

## **Asset Rule**

Buka **Settings → Assets → Asset Rule** (`/asset/asset-rule-view/`). Item menu menyatakan "Asset Rule" dan judul halaman menyatakan "Asset Rules".

![Halaman Asset Rule](media/settings-asset-rule.png)

1. Grup Assets
2. Asset Fine

- **Enable Asset Fine** adalah satu-satunya pengaturan. Nonaktif secara bawaan dan aktif di contoh. Ketika aktif, dan modul Payroll terpasang, formulir yang mencatat pengembalian aset mendapat tombol **Add Fine** bagi orang yang boleh menambah pinjaman (izin *add loan account*). Denda disimpan sebagai "fine" dalam daftar pinjaman dan potongan Payroll terhadap karyawan dan aset tersebut. Ketika nonaktif tombolnya hilang, dan formulir denda menolak terbuka dengan "Asset fine is not enabled." (dibaca dari kode produk).
- Sakelar memerlukan izin *change asset general setting*. Orang yang hanya boleh melihatnya melihat sakelar tetapi tidak dapat mengubahnya. Ravi dan Sofia melihat halaman kosong dan Tom tidak memiliki entri menu untuknya.
- Membuka halaman ini membuat baris pengaturan perusahaan (nonaktif) jika belum ada, yang tidak berbahaya (dibaca dari kode produk).
