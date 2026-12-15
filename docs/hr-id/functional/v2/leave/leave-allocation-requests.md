# **Permohonan Alokasi Cuti**

Permohonan alokasi menambahkan hari ke saldo. Permohonan ini mengubah jumlah hari yang dimiliki seseorang, bukan kapan mereka cuti.

Permohonan alokasi meminta hari tambahan pada saldo. Misalnya seseorang meminta lebih banyak Cuti Besar (Casual Leave), atau HR menambah Cuti Sakit setelah habis digunakan. Permohonan ini mengubah jumlah hari yang dimiliki seseorang, bukan kapan mereka cuti.

Buka **Leave → Leave Allocation Request**. Tab pertama, **My Leave Allocation Request**, mencantumkan permohonan Anda sendiri. Tab kedua, **Leave Allocation Requests**, mencantumkan milik semua orang. HR melihat semua, dan manajer melihat tim mereka.

![Tab Permohonan Alokasi Cuti dengan pencarian, filter, aksi, buat, chip status, dan aksi baris](media/allocation-list.png)

1. Tab
2. Pencarian
3. Filter
4. Aksi
5. Buat
6. Pilih
7. Chip status
8. Aksi baris

Kolomnya adalah Employee, Leave Type, Requested Days, Created By, Status, Description, dan Comment. Chip berwarna memfilter berdasarkan **Rejected**, **Requested**, dan **Approved**. Anda dapat memfilter berdasarkan jenis cuti, karyawan, pembuat, rentang hari, atau status.

**Actions** berisi opsi massal. Centang baris yang Anda inginkan (atau gunakan **Select** untuk memilih semuanya), lalu pilih **Bulk Approve**, **Bulk Reject**, atau **Delete** untuk menerapkannya pada semua permohonan yang dicentang sekaligus. HR dengan izin yang tepat juga mendapatkan **Bulk Allocate Leave**. Opsi ini memberikan jumlah hari yang sama dari satu jenis cuti kepada banyak karyawan sekaligus, dengan deskripsi dan saklar **Approve** yang menyetujui setiap permohonan saat dibuat.

Ikon barisnya adalah **Approve**, **Reject**, **Edit**, dan **Delete**. Approve berfungsi selama permohonan berstatus *Requested*. Reject berfungsi selama statusnya *Requested* atau *Approved*. Edit dan Delete hanya berfungsi selama statusnya *Requested*.

## **Ajukan alokasi**

![Formulir permohonan alokasi](media/allocation-create-form.png)


*Formulir permohonan alokasi.*

- **Leave Type** — jenis cuti yang ingin Anda dapatkan hari tambahan. Jenis kompensasi tidak ditawarkan, karena hari-hari itu diperoleh melalui [permohonan kompensasi](/hr-id/functional/v2/leave/compensatory-leave-requests).
- **Employee** — defaultnya Anda. Manajer dan orang dengan izin dapat memilih seseorang yang mereka kelola.
- **Requested Days** — berapa hari tambahan yang Anda minta.
- **Attachment** — file pendukung opsional.
- **Description** — mengapa Anda membutuhkan hari tersebut. Wajib diisi.

Setiap permohonan dimulai sebagai *Requested* dan menunggu manajer atau HR.

## **Setujui atau tolak**

![Detail permohonan alokasi yang menunggu dengan tombol Setujui, Tolak, Edit, dan Delete](media/allocation-detail.png)

1. Karyawan
2. Kolom-kolom
3. Tombol-tombol

Detail menampilkan hari yang diminta, jenis cuti, tanggal dibuat, siapa yang membuatnya, dan deskripsi. Tombol **View attachment** muncul saat file ditambahkan, dan permohonan yang ditolak juga menampilkan **Reason for Rejection**-nya. Untuk permohonan yang sudah diputuskan, tombol yang tidak lagi berlaku dinonaktifkan.

**Approve** langsung menambahkan hari ke hari tersedia karyawan dan memberi tahu mereka. Jika mereka belum memiliki saldo jenis tersebut, saldo dibuat. **Reject** meminta alasan terlebih dahulu. Menolak permohonan yang sudah disetujui mengambil kembali hari-harinya, tetapi tidak pernah di bawah nol. Dalam buku besar perubahan muncul sebagai baris **Balance updated**. Kartu **Pending Allocation Requests** pada dasbor menaut ke sini, difilter ke *Requested*.
