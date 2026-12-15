# **Saldo Cuti**

**Leave Balances** menunjukkan berapa hari yang dimiliki setiap karyawan dari setiap jenis cuti, dan merupakan tempat jenis cuti ditugaskan.

Buka **Leave → Leave Balances**. Ini menampilkan saldo semua orang di satu tempat. Berbeda dengan kartu di Permohonan Cuti Saya yang hanya menampilkan milik Anda. Manajer pelapor dapat membukanya dan mengelola timnya tanpa izin tambahan. Orang dengan izin penuh melihat semua orang.

![Daftar Semua Saldo Cuti dikelompokkan per jenis cuti, dengan pencarian, filter, aksi, buat, pilih, judul grup, dan ikon baris](media/balances-list.png)

1. Pencarian
2. Filter dan Aksi
3. Buat
4. Pilih
5. Judul grup dengan tombol Assign Leave-nya sendiri
6. Expand All dan Collapse All
7. Ikon baris

Halaman terbuka dikelompokkan per jenis cuti. Setiap judul grup menampilkan jenis cuti, berapa saldo di dalamnya, pintasan **Assign Leave** untuk jenis tersebut, dan kontrol halamannya sendiri. **Expand All** dan **Collapse All** membuka atau menutup semua grup. Anda dapat mengubah pengelompokan dari bilah di atas tabel, atau menambah tingkat kedua dengan **Add level**. Kolomnya adalah Employee, Badge ID, Leave Type, Available Days, Carryforward Days, Total Leave Days, Assigned Date, dan Taken Leaves. Ketika daftar tidak dikelompokkan, kolom **History** juga muncul. Jenis cuti tanpa batas menampilkan **No Limit**. **Taken Leaves** menghitung cuti yang disetujui yang dimulai pada atau setelah tanggal penugasan. **Actions** pada bilah navigasi berisi opsi massal. Centang baris yang Anda inginkan (atau gunakan **Select** untuk memilih semuanya), lalu pilih aksi untuk menerapkannya pada semua baris yang dicentang sekaligus, seperti **Delete** atau **Export**. **Import** memuat saldo dari spreadsheet dan tidak memerlukan baris yang dicentang.

Tiga ikon di akhir baris adalah:

- **Leave Ledger** membuka rekening berjalan. Titik merah kecil padanya berarti reset atau kedaluwarsa akumulasi terlambat.
- **Edit** mengubah hari tersedia dan akumulasi.
- **Delete** menghapus saldo.

**Create** hanya muncul jika Anda memiliki izin untuk menambah saldo.

## **Tugaskan jenis cuti**

![Formulir Assign Leaves dengan pemilih jenis cuti dan karyawan](media/balances-assign-form.png)


*Formulir Assign Leaves.*

- **Leave Type** — jenis cuti yang ditugaskan. Anda dapat memilih beberapa. Jenis cuti kompensasi ditawarkan hanya selama cuti kompensasi aktif.
- **Employee** — orang yang ditugaskan. Anda dapat memilih beberapa. Pemilih memiliki pintasan **Filter** yang mempersempit daftar, misalnya berdasarkan departemen, sehingga Anda tidak perlu menggulir.

Menyimpan membuat satu saldo untuk setiap kombinasi karyawan dan jenis cuti yang belum ada. Saldo dimulai dengan **Total Days** jenis cuti. Kombinasi yang sudah ada dilewati dengan pesan, dan setiap orang diberi tahu tentang saldo baru.

Jika karyawan tidak memenuhi [syarat kelayakan](/hr-id/functional/v2/leave/configuration#eligibility-conditions) jenis cuti, mereka dilewati dan peringatan menyebutkan orang, jenis cuti, dan alasannya.

Anda juga dapat menugaskan dari **Configuration → Leave Types**. Dialog tersebut memungkinkan Anda mengatur jumlah hari awal yang berbeda untuk setiap orang.

## **Perbarui beberapa saldo sekaligus**

Centang baris. Tiga tombol muncul di atas tabel.

![Dua saldo dipilih dengan tombol Unselect, Select, dan Update](media/balances-selected.png)

1. Tombol-tombol pilihan
2. Baris yang dipilih

![Formulir pembaruan massal untuk saldo cuti](media/balances-bulk-update-form.png)

1. Add Available Days

*Opsi ini menambah ke setiap saldo terpilih, sedangkan kolom lain mengganti nilai. Jendela diberi judul dengan jumlah catatan terpilih.*

**Update** hanya mengubah kolom yang Anda isi, untuk semua yang dipilih.

- **Leave type** — memindahkan saldo terpilih ke jenis cuti lain.
- **Available days** — mengganti hari tersedia pada setiap saldo terpilih.
- **Carryforward days** — mengganti hari akumulasi.
- **Total leave days** — mengganti total hari cuti.
- **Assigned date** — mengganti tanggal penugasan.
- **Add Available Days (1)** — menambah angka ini ke setiap saldo terpilih alih-alih menggantinya. Ini berguna untuk tambahan, seperti satu hari ekstra untuk seluruh tim.

Setiap perubahan disimpan dengan cara normal, sehingga total dihitung ulang dan perubahan muncul di setiap buku besar.

## **Edit saldo**

![Formulir edit dengan hari tersedia dan hari akumulasi](media/balances-edit-form.png)


*Formulir edit untuk satu saldo.*

- **Available Days** — hari yang masih dapat diambil karyawan.
- **Carryforward Days** — hari yang dibawa dari periode terakhir.

**Total Leave Days** tidak dapat diedit. Angka dihitung untuk Anda. Karyawan diberi tahu ketika saldo mereka diedit, dan perubahan muncul di buku besar.

## **Detail saldo**

![Detail saldo dengan jenis cuti, hari tersedia, akumulasi, total, tanggal penugasan, dan tanggal reset](media/balances-detail.png)

1. Karyawan
2. Kolom-kolom
3. Edit dan Delete
4. Panah sebelumnya dan berikutnya

Klik baris untuk membuka detail. Detail menambahkan **Leave Reset Date**, tanggal saldo ini direset berikutnya, yang bukan kolom di tabel.

## **Bagaimana saldo berubah**

Saldo bergerak dengan cara berikut, dan masing-masing meninggalkan baris di buku besarnya.

- **Penugasan.** Saldo dibuat dengan Total Days jenis cuti.
- **Cuti yang disetujui.** Harinya diambil. Persetujuan manajer menggunakan hari akumulasi terlebih dahulu. Jenis cuti yang tidak memerlukan persetujuan menggunakan hari tersedia terlebih dahulu.
- **Cuti yang ditolak atau dibatalkan.** Hari kembali.
- **Permohonan alokasi yang disetujui.** Hari ditambahkan. Menolak yang sudah disetujui mengambilnya kembali.
- **Permohonan kompensasi yang disetujui.** Hari ditambahkan ke jenis cuti kompensasi.
- **Reset.** Hari yang tidak terpakai (tersedia ditambah akumulasi) dipindahkan ke akumulasi, hingga maksimum jenis cuti, dan Available Days kembali ke Total Days. Dengan *No Carry Forward*, hari yang tidak terpakai hilang.
- **Kedaluwarsa akumulasi.** Hari akumulasi turun ke nol ketika tanggal kedaluwarsa berlalu.
- **Edit manual atau pembaruan massal.**

## **Lihat juga**

- [Tugaskan cuti kepada karyawan](/hr-id/functional/v2/leave/guides/assign-leave-to-employees)
- [Buku Besar Cuti dan Reset](/hr-id/functional/v2/leave/leave-ledger)
