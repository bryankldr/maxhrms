# **Permohonan Cuti Saya**

**My Leave Requests** adalah tempat Anda melihat saldo cuti Anda sendiri, mengajukan cuti, dan meminta pembatalan cuti yang disetujui.

Buka **Leave → My Leave Requests**. Setiap karyawan memiliki halaman ini. Halaman menampilkan saldo Anda, permohonan Anda, dan tombol untuk mengajukan.

![Permohonan Cuti Saya dengan kartu saldo, satu kartu dibentangkan, pencarian, filter, buat, dan chip status](media/my-requests.png)

1. Kartu-kartu saldo
2. Kotak prediksi yang dibentangkan
3. Pencarian
4. Filter dan Aksi
5. Buat
6. Chip status
7. Aksi baris

*Baris yang ditandai di sini adalah cuti yang pembatalannya telah diminta, sehingga ikon-ikonnya dinonaktifkan.*

Setiap kartu adalah satu jenis cuti yang Anda miliki saldonya. Menampilkan **Available Leave Days** dan **Total Leave Taken**. Jenis cuti tanpa batas hari menampilkan **No Limit**. Klik **More details** untuk melihat **Carryforward Leave Days** dan **Total Leave Days** Anda, serta dua kotak yang melihat ke depan:

- **Carry Forward Expiry** memberikan tanggal hari akumulasi hangus dan berapa banyak yang akan hilang, atau *Nothing to expire*.
- **Next Leave Reset** memberikan tanggal saldo direset dan apa yang akan Anda miliki tepat setelahnya.

Klik kartu untuk membuka formulir Pengajuan dengan jenis cuti tersebut sudah dipilih. Anda hanya melihat jenis cuti yang diberikan HR kepada Anda. Jenis cuti kompensasi hanya tampil ketika cuti kompensasi diaktifkan.

Tabel mencantumkan permohonan Anda. Klik chip berwarna untuk menampilkan satu status. Kolomnya adalah Leave Type, Start Date, End Date, Requested Days, dan Status. Permohonan yang menunggu beberapa penyetuju menampilkan kemajuannya, misalnya *1 / 2 Approved*. **Actions** pada bilah navigasi berisi opsi massal. Centang baris yang Anda inginkan (atau gunakan **Select** untuk memilih semuanya), lalu pilih aksi untuk menerapkannya pada semua baris yang dicentang sekaligus. Di sini satu-satunya aksi massal adalah **Delete**, yang menghapus permohonan yang dicentang dan masih berstatus *Requested*.

Statusnya adalah:

| Status | Arti |
|---|---|
| **Requested** | Menunggu keputusan. |
| **Approved** | Diterima. Hari-hari dipotong dari saldo. |
| **Cancel Requested** | Karyawan meminta membatalkan cuti yang disetujui. Tetap berlaku sampai manajer memutuskan. |
| **Cancelled** | Pembatalan disetujui. Hari-hari kembali. |
| **Rejected** | Ditolak. Hari yang telah diambil dikembalikan. |

Tiga ikon di akhir baris adalah **Cancel**, **Edit**, dan **Delete**. Edit dan Delete hanya berfungsi selama permohonan berstatus *Requested*. Cancel berfungsi untuk cuti yang disetujui yang belum berakhir dan yang belum Anda minta pembatalannya.

## **Ajukan cuti**

Klik **Create**. Klik kartu saldo untuk memulai dengan jenis cutinya sudah dipilih.

Anda juga dapat mengajukan dari halaman mana pun, tanpa membuka modul Cuti. Panah merah di kiri bawah layar adalah **Quick Actions**. Klik dan baris tombol bundar meluncur keluar.

![Baris Quick Actions terbuka di kiri bawah, dengan tombol Create Leave Request](media/quick-action-leave.png)

1. Panah Quick Actions
2. Tombol Create Leave Request

Tombol kalender dengan tanda plus (2) adalah **Create Leave Request**. Arahkan pointer ke tombol untuk melihat namanya. Tombol membuka formulir yang sama dengan **Create**, dalam jendela di atas halaman tempat Anda berada. Tombol lain memulai tiket, permohonan aset, reimbursement, permohonan jenis kerja, permohonan shift, atau permohonan absensi, dan orang yang dapat menambah pengumuman juga mendapatkan tombol pengumuman. Mana yang Anda lihat bergantung pada modul yang terinstal.

![Formulir pengajuan cuti dengan badge hari tersedia, jenis cuti, tanggal, lampiran, dan deskripsi](media/apply-leave-form.png)

1. Badge Available Leaves
2. Pending Leaves Requests
3. Peringatan hari libur

*Mereka muncul setelah Anda memilih jenis cuti dan tanggal.*

- **Leave Type** — jenis cuti yang Anda inginkan. Hanya mencantumkan jenis yang Anda miliki saldonya.
- **Start date** dan **Start Date Breakdown** — hari pertama cuti, dan apakah Anda mengambil **Full Day** atau setengah hari.
- **End date** dan **End Date Breakdown** — hari terakhir cuti, dengan pilihan penuh atau setengah hari yang sama. Untuk satu hari, gunakan tanggal yang sama di kedua tempat.
- **Attachment** — JPG, PNG, atau PDF opsional, misalnya surat keterangan dokter. Menjadi wajib ketika jenis cuti menentukannya.
- **Description** — mengapa Anda membutuhkan cuti. Wajib diisi.

Setelah Anda memilih jenis dan tanggal, item tambahan muncul di atas formulir:

- **Available Leaves (1)** adalah saldo yang akan dinilai permohonan ini. Berubah merah ketika saldo nol atau terlalu kecil. Manajer dan HR juga melihat **ikon info** kecil padanya, dijelaskan di bawah.
- **Pending Leaves Requests (2)** menghitung permohonan menunggu lain Anda untuk jenis ini. Mereka ditahan terhadap saldo Anda untuk periode yang sama.
- **Bar kuning (3)** memperingatkan bahwa tanggal mencakup hari libur perusahaan. Di sini adalah Founders Day.
- *The selected dates result in 0 leave days for this leave type. This request cannot be submitted.* muncul ketika setiap hari adalah hari libur atau hari libur mingguan yang tidak dibebankan jenis cuti ini.

Hari yang dibebankan dihitung untuk Anda dari tanggal dan pilihan setengah hari. Hari libur dan hari libur mingguan dikecualikan hanya ketika jenis cuti diatur untuk mengecualikannya.

Manajer pelapor dan HR juga mendapatkan **ikon info** pada badge. Ikon membuka tabel prediksi, dijelaskan di [Cuti prediktif](/hr-id/functional/v2/leave/forecasted-leave). Karyawan yang bukan manajer hanya melihat angka saldo.

Ketika Anda menekan **Save**, jenis cuti yang tidak memerlukan persetujuan langsung disetujui dan hari dipotong. Jika tidak, permohonan pergi ke manajer pelapor Anda, yang diberi tahu melalui notifikasi dan email. Jika [aturan persetujuan](/hr-id/functional/v2/leave/configuration#multiple-approval-rules) cocok dengan permohonan Anda, permohonan pergi ke penyetuju yang disebut dalam aturan tersebut, dan hanya mereka yang dapat menyetujuinya.

Permohonan tidak dapat disimpan ketika:

- Anda sudah memiliki permohonan aktif atas tanggal tersebut (permohonan setengah hari pertama dan kedua pada hari yang sama diizinkan);
- jenis cuti memerlukan lampiran dan tidak ada;
- tanggal menghasilkan nol hari cuti;
- saldo tidak mencakup hari-harinya, bahkan setelah prediksi;
- tanggal jatuh pada [Periode Cuti Terbatas](/hr-id/functional/v2/leave/restricted-leave-periods) yang berlaku bagi Anda;
- tanggal mulai berada di masa lalu dan tanggal lampau dimatikan di [Aturan Cuti](/hr-id/functional/v2/leave/leave-rules).

Superuser dikecualikan dari dua pemeriksaan terakhir.

## **Batalkan cuti yang disetujui**

Anda tidak dapat membatalkan cuti yang disetujui secara langsung. Anda meminta manajer Anda.

![Dialog Request Cancellation dengan kotak alasan dan tombol Submit](media/my-requests-cancel.png)


*Jendela Request Cancellation. Hanya memiliki satu kotak, **Reason for Cancellation**, dan tombol **Submit**.*

1. Klik **Cancel** pada baris atau di tampilan detail dan ketik alasan di **Reason for Cancellation**. Wajib diisi. Lalu tekan **Submit**.
2. Status menjadi **Cancel Requested**. Manajer pelapor Anda diberi tahu, dan alasan Anda ditambahkan ke komentar permohonan.
3. Sampai mereka memutuskan, cuti masih berlaku. Hari tetap diambil dan tanggal masih menunjukkan sebagai cuti.
4. Jika mereka menyetujui, status menjadi **Cancelled** dan hari kembali ke saldo Anda. Jika mereka menolak, cuti kembali ke **Approved** persis seperti semula.

Anda hanya dapat meminta sekali per cuti. Jika pembatalan ditolak, Anda tidak dapat meminta lagi, jadi bicarakan dengan manajer atau HR Anda. Cuti yang sudah berakhir tidak dapat dibatalkan.

![Detail permohonan cuti dengan pembatalan tertunda dan tombol yang dinonaktifkan](media/my-request-detail.png)

1. Detail, dengan status Cancel Requested
2. Tombol, kini dinonaktifkan

Klik baris untuk melihat detailnya. Sebelum Anda meminta pembatalan, tombol **Cancel** aktif. Setelah Anda meminta, tombol terbaca **Cancellation Requested** dan tidak dapat ditekan, dan **Edit** serta **Delete** juga dinonaktifkan. Panah di bagian atas berpindah ke permohonan sebelumnya atau berikutnya. Alasan penolakan, lampiran, dan daftar penyetuju juga ditampilkan di sini, jika permohonan memilikinya.

Ketika Anda menekan **Submit** pada jendela pembatalan, MAX HRMS meminta konfirmasi: *Submit a cancellation request to your manager? The leave stays approved until it is accepted.* Tekan **Confirm** untuk mengirimnya.

## **Lihat juga**

- [Mengapa permohonan cuti menghitung akhir pekan sebagai hari cuti?](/hr-id/functional/v2/leave/help/why-does-a-leave-request-count-the-weekend-as-leave-days)
- [Mengapa karyawan dapat meminta hari cuti lebih banyak daripada saldo?](/hr-id/functional/v2/leave/help/why-can-an-employee-request-more-leave-days-than-the-balance)
- [Cuti prediktif](/hr-id/functional/v2/leave/forecasted-leave)
