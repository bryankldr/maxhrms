# **Konfigurasi Cuti**

**Configuration** adalah tempat jenis cuti dan aturan persetujuan ganda didefinisikan.

Buka **Leave → Configuration**. Halaman ini memiliki dua tab: **Leave Types** dan **Multiple Approval Rules**.

## **Jenis Cuti**

Jenis cuti mendefinisikan jenis cuti dan perilakunya. Menetapkan pembayaran, jatah, reset dan akumulasi, apakah memerlukan persetujuan, dan hari mana yang dihitung terhadap saldo.

![Daftar Jenis Cuti dengan tab, pencarian, filter, buat, chip berbayar dan tidak berbayar, kolom pembayaran dan syarat, serta aksi baris](media/types-list.png)

1. Tab
2. Pencarian
3. Filter
4. Buat
5. Chip Paid dan Un Paid
6. Kolom Payment
7. Kolom Conditions
8. Aksi baris

Kolomnya adalah Leave Type, Payment (seperti *Paid*, *Unpaid*, atau *Custom (50%)*), Total Days, Approval, Carry Forward, Encashable, dan Conditions. Dua chip di atas tabel memfilter berdasarkan jenis pembayaran. Ikon baris dari kiri ke kanan:

- **Assign** memberikan jenis cuti kepada satu atau lebih karyawan.
- **Run missed resets** dinonaktifkan kecuali beberapa saldo jenis ini terlambat. Tooltip-nya menjelaskan mengapa.
- **Update** membuka formulir edit.
- **Delete** menghapus jenis cuti.

### **Detail jenis cuti**

Klik baris. Contoh kami, Executive Leave, memiliki setiap opsi aktif kecuali syarat.

![Detail jenis Executive Leave dengan gaji kustom, reset tahunan, dan akumulasi yang kedaluwarsa](media/types-detail.png)

1. Nama
2. Kolom saldo, reset, dan akumulasi
3. Durasi kedaluwarsa
4. Pembayaran, persetujuan, dan pengecualian
5. Syarat
6. Assign, Edit, dan Delete

Tampilan menampilkan Total Days, Reset dengan periode, bulan, dan harinya, Carryforward Type dengan maksimum dan durasi kedaluwarsa, Payment Type, Require Approval, Require Attachment, dua saklar pengecualian, Encashable, dan Conditions. **Period In** adalah kolom internal yang selalu dalam hari. **Assign** di sini bekerja sama seperti pada daftar.

### **Buat jenis cuti**

Klik **Create**. Formulir memiliki dua langkah, **Basic Details** dan **Leave Rules**. Berpindah antar langkah dengan **Next** dan **Previous**, atau klik header langkah. Semua disimpan bersama ketika Anda menekan **Save** pada langkah terakhir. Langkah dengan masalah menampilkan bendera merah pada headernya.

![Buat Jenis Cuti, langkah 1, dengan nama, pembayaran kustom, aturan permohonan, pengecualian, dan ikon](media/types-create-basic.png)

1. Payment Percentage

*Muncul hanya ketika Leave Payment adalah Custom. Ini adalah langkah 1, Basic Details.*

**Basic Details**

- **Name** — nama jenis cuti, ditampilkan di mana-mana dalam aplikasi.
- **Leave Payment** — **Paid**, **Unpaid**, atau **Custom**. Cuti berbayar tidak dipotong dari slip gaji, cuti tidak berbayar adalah kehilangan gaji, dan Custom membayar hanya sebagian hari.
- **Payment Percentage (1)** — ditampilkan hanya untuk Custom. Persentase gaji harian untuk setiap hari cuti jenis ini, dari 0 hingga 100, dan wajib diisi.
- **Require Approval** — aktif secara default. Jika nonaktif, permohonan disetujui seketika diajukan dan hari langsung dipotong.
- **Require Attachment** — mewajibkan karyawan melampirkan dokumen, misalnya surat keterangan dokter.
- **Encashable** — memungkinkan hari yang tidak terpakai dibayar tunai.
- **Exclude Company Weekoff** — mengeluarkan hari libur mingguan dan hari libur pada jadwal kerja karyawan dari hitungan.
- **Exclude Holidays** — mengeluarkan hari libur umum yang berlaku bagi karyawan tersebut.
- **Icon** — JPG, PNG, atau SVG opsional. Tanpa satu pun, avatar dari nama digunakan.

Dua saklar pengecualian saling independen. Setengah hari yang jatuh pada tanggal yang dikecualikan memotong setengah hari. Jika setiap hari permohonan dikecualikan, permohonan tidak dapat diajukan.

![Buat Jenis Cuti, langkah 2, dengan reset diatur tahunan dan akumulasi yang kedaluwarsa](media/types-create-rules.png)

1. Reset Month dan Reset Day
2. Kolom akumulasi
3. Kolom kedaluwarsa

*Mereka bergantung pada Reset Period, dan kolom kedaluwarsa hanya muncul untuk Carry Forward with Expire. Ini adalah langkah 2, Leave Rules.*

**Leave Rules**

- **Limit Leave Days** — aktif secara default dan menampilkan **Total Days**. Matikan untuk jenis cuti tanpa batas. Saldo kemudian menampilkan **No Limit**, setiap permohonan cocok, dan tidak ada kolom Total Days atau reset yang ditampilkan.
- **Total Days** — jatahnya. Jika jenis ini direset, inilah yang dipulihkan setiap reset.
- **Reset Leave Balance** — mengaktifkan reset otomatis.
- **Reset Period** — **Yearly**, **Monthly**, **Weekly**, atau **Custom**. Mengubah kolom di sampingnya **(1)**: **Reset Month** dan **Reset Day** untuk tahunan, **Reset Day** untuk bulanan, **Reset Weekday** untuk mingguan, atau **Custom Reset Days** untuk jumlah hari biasa. **Reset Day** menawarkan 1st hingga 31st dan **Last Day**.
- **Carryforward Type (2)** — ditampilkan saat Reset aktif. **No Carry Forward** kehilangan hari yang tidak terpakai. **Carry Forward** menyimpannya hingga **Carryforward Maximum**, dan maksimum kosong membawa semua. **Carry Forward with Expire** menyimpannya untuk waktu terbatas dan menampilkan kolom kedaluwarsa.
- **Expiry Method (3)** — **First Expiry Date**, di mana hari akumulasi semua orang kedaluwarsa pada satu tanggal bersama, atau **Employee Assignment Date**, di mana kedaluwarsa tiap orang dihitung dari tanggal penugasan mereka sendiri dan **First Expiry Date** tidak ditampilkan. Setelah tanggal berlalu, kedaluwarsa berikutnya satu durasi kemudian.
- **First Expiry Date (3)** — tanggal kedaluwarsa bersama untuk metode First Expiry Date.
- **Carryforward Expires In** dan **Carryforward Expiry Period (3)** — durasinya dan satuannya (Day, Month, atau Year). Durasi harus di atas nol.

### **Apa yang terjadi saat Anda menyimpan**

- Jadwal reset yang diubah memindahkan tanggal reset berikutnya saldo yang ada, kecuali saldo yang resetnya sudah jatuh tempo dan saldo yang dibawa lebih awal oleh cuti prediktif.
- First Expiry Date yang diubah berlaku untuk semua orang, sehingga semua karyawan tetap kedaluwarsa bersama.
- Total Days dan pengaturan akumulasi berlaku dari reset berikutnya. Hari yang sudah digunakan atau diakumulasikan tidak dihitung ulang.

### **Tugaskan jenis cuti**

![Jendela Assign Leave dengan empat karyawan dipilih dan tabel Leave Days](media/types-assign.png)

1. Tabel Leave Days

*Muncul setelah Anda memilih orang. Ini adalah jendela Assign Leave.*

- **Employee** — orang yang diberi jenis cuti ini. Ketik nama dan klik yang cocok. Anda dapat memilih beberapa. Pemilih memiliki pintasan **Filter**.
- **Leave Days (1)** — tabel dengan kotak untuk setiap orang yang Anda pilih, terisi otomatis dengan Total Days jenis cuti. Ubah untuk memulai seseorang dengan jumlah hari penuh yang berbeda. Di sini Marcus Johnson dimulai dengan 3 hari alih-alih 24.

Karyawan yang sudah memiliki saldo jenis ini dilewati dengan pesan.

### **Jalankan reset yang terlewat**

![Konfirmasi jalankan reset yang terlewat](media/types-run-missed-resets.png)


*Jendela Jalankan reset yang terlewat, dengan pesan serta tombol **Confirm** dan **Cancel**.*

Jendela menyatakan berapa banyak saldo yang memerlukan reset. Konfirmasi dan MAX HRMS menerapkan setiap reset dan kedaluwarsa yang terlambat untuk jenis cuti tersebut. Kemudian melaporkan berapa banyak yang **Reset**, **Not due**, dan **Failed**, dengan saldo sebelum dan sesudah setiap orang. Satu kegagalan tidak menghentikan yang lain. Reset ini tercatat sebagai **Manual**. Memerlukan izin untuk mengubah jenis cuti.

### **Syarat kelayakan**

Jenis cuti dapat membawa syarat yang menentukan siapa yang dapat ditugaskan kepadanya. Diperiksa saat Anda menugaskannya, dari kedua aksi Assign atau dari **Create** pada Saldo Cuti. Orang yang tidak memenuhi syarat dilewati dengan peringatan.

| Syarat | Seseorang memenuhi syarat ketika |
|---|---|
| **Gender** | jenis kelamin mereka cocok dengan nilai |
| **Marital Status** | status pernikahan mereka cocok dengan nilai |
| **Nationality** | negara mereka cocok dengan nilai |
| **Department** | departemen mereka cocok dengan nilai |
| **Employment Type** | jenis pekerjaan mereka cocok dengan nilai |
| **Grade** | jabatan mereka cocok dengan nilai |
| **Once Per Employment** | mereka belum memiliki saldo jenis cuti ini |

Pencocokan mengabaikan huruf besar dan kecil. Orang tanpa nilai tercatat untuk kolom tersebut tidak diblokir olehnya. Semua syarat harus terpenuhi. Kolom **Conditions** menunjukkan apa yang dimiliki setiap jenis cuti.

## **Aturan Persetujuan Ganda**

Aturan menetapkan rantai penyetuju alih-alih hanya manajer pelapor. Misalnya dapat mewajibkan baik kepala tim maupun kepala departemen menyetujui cuti lebih dari beberapa hari. Aturan dicocokkan berdasarkan **departemen** dan jumlah hari yang diminta. Tidak terikat pada jenis cuti.

Ketika aturan cocok dengan permohonan, rantai menggantikan persetujuan biasa oleh manajer pelapor. Hanya orang dalam rantai yang dapat menyetujui permohonan tersebut. Jika manajer pelapor karyawan tetap harus ikut serta, tambahkan **Reporting Manager** sebagai salah satu langkah.

Buka tab **Multiple Approval Rules**.

![Daftar Aturan Persetujuan Ganda dengan pencarian, filter, buat, kolom manajer persetujuan, dan aksi baris](media/rules-list.png)

1. Pencarian
2. Filter
3. Buat
4. Kolom Approval Managers
5. Aksi baris

Kolomnya adalah Department, Condition Field, Condition Operator, Condition Value, Approval Managers, dan Company.

![Formulir Buat Kondisi Persetujuan Ganda dengan kondisi rentang dan baris manajer tambahan](media/rules-create-form.png)

1. Starting Value dan Ending Value
2. Add Manager

*Dua nilai ini menggantikan kotak nilai tunggal ketika operator Range dipilih, dan Add Manager menambahkan langkah ke rantai.*

- **Department** — aturan hanya cocok dengan permohonan dari departemen ini.
- **Condition Field** — saat ini satu-satunya pilihan adalah **Leave Requested Days**.
- **Condition Operator** — Equal, Not Equal, Range, Less Than, Greater Than, Less Than or Equal To, Greater Than or Equal To, atau Contains.
- **Condition Value** — angka yang dibandingkan. Dengan **Range (1)** Anda memasukkan **Starting Value** dan **Ending Value** sebagai gantinya, dan permohonan cocok ketika harinya berada di antara keduanya, inklusif. Hari yang dibandingkan adalah hari yang benar-benar dibebankan, setelah hari libur dan hari libur mingguan yang dikecualikan.
- **Approval Manager** — penyetuju pertama. Pilih **Reporting Manager** atau orang bernama.

Klik **Add Manager (2)** untuk setiap langkah berikutnya. Setiap baris yang ditambahkan memiliki pemilih sendiri dan ikon hapus. Tidak ada seret untuk mengubah urutan, jadi hapus dan tambahkan kembali baris untuk mengubah urutan. Anda dapat mencampur orang bernama dan **Reporting Manager** dalam satu rantai.

![Detail aturan yang memerlukan tiga penyetuju secara berurutan](media/rules-detail.png)

1. Departemen
2. Kolom-kolom
3. Aturan dalam kata-kata sederhana
4. Edit dan Delete

Cara kerjanya ketika seseorang meminta cuti:

1. Penyetuju pertama diberi tahu dan harus menyetujui sebelum siapa pun setelahnya melihatnya.
2. Ketika mereka menyetujui, penyetuju berikutnya diberi tahu, dan seterusnya.
3. Cuti menjadi **Approved**, dan hari-hari dipotong, hanya ketika penyetuju terakhir menandatangani.
4. Jika penyetuju mana pun menolak, seluruh permohonan langsung ditolak.

Superuser dapat menyetujui atau menolak pada langkah mana pun. Jika karyawan disebut sebagai penyetuju mereka sendiri, langkah itu ditandai disetujui sehingga rantai tidak macet. Hanya satu aturan berlaku per permohonan, yang pertama yang cocok dengan departemen, sehingga hindari aturan yang tumpang tindih. Ini terpisah dari saklar **Require Approval** milik jenis cuti. Mengedit atau menghapus aturan hanya memengaruhi permohonan mendatang. Selama permohonan bergerak melalui rantainya, daftar Permohonan Cuti menampilkan kemajuannya, misalnya *1 / 3 Approved*.

## **Lihat juga**

- [Siapkan jenis cuti dan akumulasi](/hr-id/functional/v2/leave/guides/set-up-leave-types-and-carry-forward)
- [Tugaskan cuti kepada karyawan](/hr-id/functional/v2/leave/guides/assign-leave-to-employees)
- [Mengapa permohonan cuti menghitung akhir pekan sebagai hari cuti?](/hr-id/functional/v2/leave/help/why-does-a-leave-request-count-the-weekend-as-leave-days)
