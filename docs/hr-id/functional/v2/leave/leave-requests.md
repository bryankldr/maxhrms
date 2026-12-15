# **Permohonan Cuti**

**Leave Requests** mencantumkan permohonan cuti yang diputuskan oleh HR, manajer, dan penyetuju.

Buka **Leave → Leave Requests**. Ini adalah tampilan untuk HR dan manajer. Orang dengan izin *view leave request* melihat semua orang. Manajer pelapor biasa hanya melihat timnya sendiri. Penyetuju yang disebut dalam [aturan persetujuan ganda](/hr-id/functional/v2/leave/configuration#multiple-approval-rules) juga melihat permohonan yang menunggu mereka.

![Daftar Permohonan Cuti dengan pencarian, filter, aksi, buat, pilih, chip status, dan aksi baris](media/requests-list.png)

1. Pencarian
2. Filter
3. Aksi
4. Buat
5. Pilih
6. Filter cepat dan chip status, di sini dengan Requested dipilih
7. Permohonan yang menunggu dua penyetuju
8. Aksi baris

Anda dapat memfilter berdasarkan karyawan, jenis cuti, status, departemen, jabatan, shift, jenis kerja, manajer pelapor, dan tanggal. Chip berwarna di atas tabel memfilter berdasarkan status dalam satu klik. Di sini **Requested** dipilih, sehingga hanya permohonan yang menunggu tampil dan filter aktif muncul sebagai chip di bawah kotak pencarian. **Select** memilih semua baris yang cocok dengan filter, bukan hanya halaman yang Anda lihat. Tabel dapat diurutkan dan dikelompokkan.

Selain kolom biasa, tabel menampilkan **Available Balance** (saldo karyawan saat ini untuk jenis cuti tersebut) dan **Leave Clash** (berapa banyak permohonan lain yang tumpang tindih, lihat [Benturan Cuti](/hr-id/functional/v2/leave/leave-requests#leave-clashes)). Tombol kolom di akhir header juga mengaktifkan **Comment** dan **Penalties**. Permohonan yang menunggu rantai persetujuan menampilkan kemajuannya di **Status**, misalnya *1 / 2 Approved*.

Ikon baris dari kiri ke kanan: **Approve** (hijau), **Reject** (merah), **Penalty**, **Edit**, dan **Delete**. Ikon berfungsi atau dinonaktifkan tergantung izin Anda dan status permohonan. Edit hanya berfungsi sampai cuti berakhir. Delete hanya berfungsi selama permohonan berstatus *Requested*.

![Menu Aksi dengan Import, Bulk Approve, Bulk Reject, Export, dan Delete](media/requests-actions-menu.png)

1. Tombol Actions
2. Menunya

- **Bulk Approve** menyetujui setiap permohonan yang dicentang yang masih berstatus *Requested*. Tidak menampilkan ringkasan prediksi terlebih dahulu.
- **Bulk Reject** meminta satu alasan dan menggunakannya untuk setiap permohonan yang dicentang.
- **Delete** menghapus permohonan yang dicentang, tetapi hanya yang masih berstatus *Requested*.
- **Import** memuat permohonan dari spreadsheet. Memerlukan izin *add leave request*.
- **Export** mengirim daftar terfilter atau pilihan Anda ke Excel.

Setelah aksi massal, jendela menyatakan berapa banyak permohonan yang diproses dan berapa yang tidak.

## **Setujui permohonan**

Anda tidak dapat menyetujui, menolak, atau menyetujui massal permohonan sendiri kecuali Anda superuser.

Persetujuan memeriksa saldo pada hari cuti **berakhir**. Tiga hal dapat terjadi.

**Cocok dengan saldo saat ini.** Permohonan disetujui dan hari-hari dipotong. Ketika manajer menyetujui, hari akumulasi karyawan digunakan terlebih dahulu, lalu hari tersedia. Karyawan diberi tahu melalui notifikasi dan email.

**Hanya cocok setelah reset.** Ini adalah [cuti prediktif](/hr-id/functional/v2/leave/forecasted-leave). Ringkasan terbuka terlebih dahulu.

![Dialog Setujui Cuti Prediktif dengan detail cuti, linimasa prediksi, dan tombol Approve](media/requests-approve-forecast.png)

1. Detail cuti
2. Kebijakan jenis cuti
3. Linimasa
4. Sudah Dipesan
5. Permohonan Ini dan Sisa Setelah Cuti Ini
6. Cancel dan Approve

Linimasa terbaca dari saldo saat ini, melalui setiap reset dan kedaluwarsa, hingga siklus tempat cuti dibebankan. **Already Booked** mencantumkan permohonan menunggu lain karyawan yang dihitung terhadap siklus yang sama. Tekan **Approve** untuk membawa saldo lebih awal ke siklus tersebut.

**Tidak cocok.** Jendela **No Available Leave** muncul.

![Dialog No Available Leave dengan karyawan, saldo, dan kekurangan, serta tombol Reset Now and Approve](media/requests-no-balance.png)


*Jendela No Available Leave, dengan karyawan, angka-angka, dan tombol **Reset Now & Approve**.*

Jendela menampilkan **Balance Now**, **Short By**, dan, ketika reset datang sebelum tanggal akhir, **Balance On End Date**. Jika mereset saldo hari ini akan mencakup cuti, Anda memiliki izin untuk mengubah saldo cuti, dan itu bukan permohonan Anda sendiri, jendela menawarkan **Reset Now & Approve**. Itu mereset saldo lebih awal, menyetujui cuti, dan menambahkan komentar *Balance reset early to approve this request*. Jika reset tetap tidak mencakupnya, tidak ada yang berubah. Dalam semua kasus lain, jendela menyatakan *The Balance Does Not Cover This Leave* dan permohonan tetap seperti semula.

Jika jenis cuti memiliki [aturan persetujuan ganda](/hr-id/functional/v2/leave/configuration#multiple-approval-rules), setiap penyetuju menandatangani bergantian. Cuti menjadi *Approved* dan hari-hari dipotong hanya ketika yang terakhir menandatangani. Superuser dapat menyetujui pada langkah mana pun. Jika penyetuju mana pun menolak, permohonan langsung ditolak.

## **Tolak permohonan**

Klik ikon merah, atau **Reject** pada tampilan detail. Reject berfungsi selama permohonan berstatus *Requested*, atau *Approved* dengan tanggal akhir yang belum berlalu. Menolak cuti yang disetujui mengembalikan harinya.

![Jendela Rejection Reason dengan kotak teks dan tombol Save](media/requests-reject-form.png)


*Jendela Rejection Reason. Ketik alasan pada kotak dan tekan **Save**. Karyawan melihatnya dalam komentar permohonan dan pada tampilan detail.*

## **Permohonan pembatalan**

Ketika karyawan meminta membatalkan cuti yang disetujui, centang dan silang pada baris berubah menjadi **Approve Cancellation** dan **Reject Cancellation**. Mereka muncul untuk orang yang dapat menyetujui cuti tersebut.

- **Approve Cancellation** (setelah Anda mengonfirmasi) mengatur cuti ke **Cancelled** dan mengembalikan hari-harinya.
- **Reject Cancellation** meminta alasan dan mengembalikan cuti ke **Approved**, dengan tanggal dan hari tidak berubah.

Baik atau tidak, karyawan diberi tahu melalui notifikasi dan email, dan keputusan Anda ditambahkan sebagai komentar. Selama pembatalan tertunda, Approve dan Reject biasa tidak berlaku. Pembatalan tidak melalui rantai persetujuan. Siapa pun yang dapat menyetujui cuti dapat memutuskan.

## **Tambahkan permohonan untuk orang lain**

Klik **Create**. Tombol **Create Leave Request** di [Quick Actions](/hr-id/functional/v2/leave/my-leave-requests#apply-for-leave) membuka formulir yang sama ini untuk siapa pun yang memiliki izin untuk menambah permohonan cuti. Orang lain mendapatkan formulir Apply mereka sendiri darinya.

![Formulir permohonan cuti untuk karyawan lain dengan badge hari tersedia dan badge tertunda](media/requests-create-form.png)

1. Badge Available Leaves dengan ikon infonya
2. Pending Leaves Requests

Formulir adalah formulir Apply dengan satu kolom tambahan. Kolomnya adalah:

- **Employee** — orang yang menjadi tujuan cuti. Menawarkan orang yang boleh Anda ajukan, yaitu tim Anda dan diri Anda. Mengubahnya memperbarui jenis cuti.
- **Leave Type** — hanya jenis yang dimiliki karyawan tersebut saldo.
- **Start date** dan **Start Date Breakdown**, **End date** dan **End Date Breakdown** — tanggalnya, masing-masing dengan pilihan **Full Day** atau setengah hari.
- **Attachment** — JPG, PNG, atau PDF opsional. Wajib ketika jenis cuti menentukannya.
- **Description** — alasannya. Wajib diisi.

Item di atas bekerja seperti ini:

- **Badge Available Leaves (1)** menunjukkan saldo karyawan untuk jenis yang dipilih. Klik **ikon info**-nya untuk membuka jendela prediksi di bawah.
- **Pending Leaves Requests : (2)** menyatakan karyawan sudah memiliki satu permohonan yang menunggu untuk jenis cuti ini. Di sini Emily Carter memiliki satu untuk 14 hingga 16 Desember.
- **Bar kuning** memperingatkan ketika tanggal mencakup hari libur perusahaan, persis seperti pada formulir Apply.

Jenis cuti yang tidak memerlukan persetujuan disetujui seketika Anda menekan **Save**. Jika tidak, permohonan dibuat sebagai *Requested* dan manajer pelapor diberi tahu.

![Jendela Prediksi Cuti dengan garis kebijakan, linimasa, cuti yang sudah dipesan, dan verdict](media/requests-forecast-table.png)

1. Garis kebijakan
2. Linimasa
3. Sudah Dipesan
4. Total
5. Verdict

Klik ikon info pada badge untuk membuka prediksi. [Cuti prediktif](/hr-id/functional/v2/leave/forecasted-leave) menjelaskan setiap bagiannya.

## **Detail permohonan**

Klik baris untuk membuka detailnya.

![Detail permohonan cuti dengan karyawan, tanggal, rantai persetujuan dua langkah, dan tombol aksi](media/requests-detail.png)

1. Karyawan
2. Kolom-kolom
3. Persetujuan Ganda
4. Tombol-tombol aksi
5. Panah sebelumnya dan berikutnya

Tampilan menampilkan karyawan beserta departemen dan jabatan, jenis cuti, hari, tanggal, siapa yang membuatnya dan kapan, serta deskripsi. Tombol **View attachment** muncul saat file ditambahkan. Tampilan menambahkan **Penalties** jika ada, dan **Multiple Approvals** ketika jenis cuti memiliki rantai persetujuan. Di sini rantainya memiliki dua langkah: penyetuju pertama belum menandai, dan yang kedua telah menyetujui. Rantai mencantumkan setiap penyetuju dan apakah mereka telah menyetujui, menolak, atau tidak merespons. Permohonan yang ditolak juga menampilkan **Reason for Rejection**. Komentar disimpan dalam utas samping.

Tombol di bagian bawah mengikuti aturan yang sama dengan ikon baris.

## **Sanksi**

Klik **Penalty** pada baris untuk mencatat sanksi atas cuti, misalnya cuti yang diambil tanpa pemberitahuan.

![Jendela sanksi dengan jenis cuti, hari yang dipotong, potong dari akumulasi dan jumlah, serta saldo karyawan](media/requests-penalty-form.png)

1. Saldo karyawan
2. Aturan yang dicantumkan jendela di bawah

- **Leave Type** — jenis cuti tempat hari dipotong. Opsional ketika **Deduct Leave** bernilai 0.
- **Deduct Leave** — berapa hari yang dipotong dari saldo. Anda tidak dapat memotong lebih dari saldo yang dimiliki.
- **Deduct From Carryforward** — centang untuk mengambil hari dari hari akumulasi alih-alih hari tersedia.
- **Penalty Amount** — jumlah uang opsional. Diambil dari slip gaji untuk tanggal tersebut.

Tabel **(1)** menampilkan saldo karyawan untuk setiap jenis cuti, sehingga Anda dapat melihat apa yang tersisa setelah pemotongan. Catatan **(2)** mengulangi aturan di atas. Sanksi muncul di kolom **Penalties** dan pada detail permohonan.

## **Benturan cuti**

Kolom **Leave Clash** menghitung permohonan aktif lain yang tumpang tindih dengan permohonan ini. Hanya orang di perusahaan yang sama yang berbagi **departemen atau jabatan** karyawan yang dihitung. Permohonan yang dibatalkan dan ditolak tidak dihitung. Klik ikonnya untuk daftar, dengan kolom **Clashed Due To** yang menyatakan departemen, jabatan, atau keduanya. Gunakan untuk menilai apakah menyetujui akan membuat tim kekurangan orang.

## **Lihat juga**

- [Setujui permohonan cuti](/hr-id/functional/v2/leave/guides/approve-a-leave-request)
- [Buat permohonan cuti untuk karyawan](/hr-id/functional/v2/leave/guides/create-a-leave-request-for-an-employee)
- [Mengapa karyawan dapat meminta hari cuti lebih banyak daripada saldo?](/hr-id/functional/v2/leave/help/why-can-an-employee-request-more-leave-days-than-the-balance)
- [Cuti prediktif](/hr-id/functional/v2/leave/forecasted-leave)
