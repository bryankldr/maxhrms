# **Slip Gaji dan Batch**

**Payslips** mencantumkan setiap slip gaji dan setiap batch, dan di sinilah Anda meninjau, menyetujui, membayar, mengirim, dan mengeditnya. Buka melalui **Penggajian → Payslips**.

## **Tab Payslips**

Buka **Penggajian → Payslips**. Halaman ini memiliki dua tab, **Payslips** dan **Batches**.

![Daftar slip gaji dengan tab, toolbar, chip status, dan aksi baris](media/payslips-list.png)

1. Tab Payslips dan Batches
2. Cari, filter, aksi, dan Generate
3. Chip status
4. Aksi pada baris

Kolomnya adalah End Date, Employee, Start date, Batch, Gross Pay, Deduction, Net Pay, History, dan Actions. Status ditampilkan sebagai bilah berwarna di awal setiap baris (abu-abu untuk Draft, oranye untuk Review Ongoing, biru untuk Confirmed, hijau untuk Paid), dan kolom status muncul di halaman batch. Slip gaji melewati empat status: **Draft**, **Review Ongoing**, **Confirmed**, dan **Paid**. Setiap baris memiliki ikon untuk mengunduh PDF, mengirim lewat email, dan menghapus. Data demo berisi 137 slip gaji secara keseluruhan. Slip gaji berbayar tidak dapat dihapus atau diedit. Panel filter menambahkan tanggal mulai dan berakhir, status terkirim lewat email, serta rentang gross, deduction, dan net pay.

## **Tab Batches**

![Tab Batches dengan periode gaji berjalan dan daftar batch](media/payslip-batches-tab.png)

1. Tab-nya
2. Periode gaji berjalan dan tautan Change-nya
3. Toolbar
4. Daftar batch

Setiap baris batch menampilkan Batch, Period, Pay date, People, Gross, Deductions, Net, dan Status. Klik sebuah batch untuk membukanya. Data demo memiliki enam batch: Agustus, September, dan Oktober 2026 (Paid), November 2026 (In Review), satu percobaan November yang dibatalkan, dan satu batch December 2026 kosong berstatus Draft.

## **Sebuah batch**

![Halaman batch dengan status, total, dan slip gaji](media/batch-detail.png)

1. Nama batch, status, dan tanggal
2. Toolbar cari, filter, dan Actions
3. Pita total
4. Chip status
5. Aksi pada baris

Pita total menampilkan jumlah slip gaji, gross, deductions, net, berapa banyak yang **perlu diperiksa** (net pay nol atau di bawah nol), dan berapa banyak yang **gagal** dibangkitkan. Perbaiki yang perlu diperiksa sebelum menyetujui.

![Menu Actions pada batch](media/batch-actions-menu.png)

1. Tombol Actions
2. Menunya

*Menu ini berisi Payslip Report, Send Via Mail, Export, dan Delete.*

![Menu Change Status pada batch](media/batch-change-status-menu.png)

1. Pilihan-pilihan status

*Untuk batch In Review, pilihannya adalah Mark As Draft, Mark As Approved, Mark As Paid, dan Mark As Cancelled.*

Batch dapat berstatus **Draft**, **In Review**, **Approved**, **Paid**, atau **Cancelled**. Gunakan **Change Status** (di bawah toolbar) untuk mengubahnya; pilihan tergantung pada status batch saat ini. Batch berbayar hanya menawarkan **Mark As Approved**. Ketika Anda menandai batch sebagai Paid, semua slip gajinya menjadi Paid. Batch yang dibatalkan dapat dibuka kembali. Menghapus slip gaji terakhir dalam batch akan mengembalikan Anda ke daftar batch.

**Mark As Approved** pada batch berbayar membatalkan pembayarannya. Di data demo kami hanya membuka konfirmasi (pada batch Oktober 2026 yang berbayar) dan membatalkannya, karena mengonfirmasi akan mengubah slip gaji yang sebenarnya.

![Konfirmasi pembatalan pembayaran](media/batch-undo-payment.png)

1. Pertanyaannya
2. "Undo the payment? The payslips go back to confirmed." dan tombol OK

Setelah Anda menekan OK, slip gaji kembali ke Confirmed dan dapat diedit lagi.

## **Sebuah slip gaji**

Klik sebuah slip gaji untuk membukanya.

![Slip gaji dengan pendapatan, penyesuaian, potongan, net pay, dan perhitungan pajak](media/payslip-detail.png)

1. Ikon mail, unduh, dan edit
2. Karyawan dan detail gaji
3. Earnings
4. Salary Adjustments dan Deductions
5. Net Pay
6. Panel Tax Working

Pita atas menampilkan badge ID, nama, departemen, dan rekening bank. Di samping ikon mail, unduh, dan edit, ada menu status slip gaji (*Confirmed* pada contoh). Di bawahnya ada **Contract Basic**, **Adjusted Basic** (setelah cuti tanpa gaji), **Paid Days** dari hari-hari dalam periode, **Loss of Pay Days**, dan **Taxable Gross**.

- **Earnings** mencantumkan gaji pokok dan setiap tunjangan, diakhiri **Gross Pay**.
- **Salary Adjustments** menampilkan loss of pay dan besarnya.
- **Deductions** mencantumkan potongan pra-pajak, potongan lainnya, dan **Income Tax**, diakhiri **Total Deductions**.
- **Net Pay** adalah Gross Pay dikurangi Total Deductions.

Pada contoh (Tom Becker, November 2026), pendapatannya mencakup reimbursement perjalanan yang disetujui dan potongannya mencakup cicilan pinjaman perbaikan mobil yang diambil sebelum pajak. Panel **Tax Working** menjelaskan pajak penghasilannya. Untuk filing status Single miliknya, panel ini mengambil taxable gross untuk periode (11,191.67), mengalikannya dengan 12 periode gaji (134,300.04), mengurangi standard deduction sebesar 15,000, menerapkan slab-slanya, lalu membagi 12 lagi, sehingga hasilnya 1,794.33. Panel juga mencantumkan apa yang tidak dimasukkan ke dalam perhitungan, seperti tunjangan yang tidak dikenakan pajak. Arahkan kursor ke ikon informasi kecil di samping sebuah baris untuk melihat cara baris tersebut dihitung. Klik ikon mail untuk mengirim slip gaji lewat email atau ikon unduh untuk PDF.

## **Mengedit slip gaji**

Selama slip gaji belum dibayar, ikon pensil (*Edit or add components*) memungkinkan Anda mengoreksinya.

![Jendela edit komponen slip gaji](media/payslip-edit-components.png)

1. Pendapatannya
2. Kotak centang untuk menghilangkan sebuah baris
3. Potongannya
4. Tambahkan baris ke slip gaji ini
5. Pratinjau langsung
6. Simpan

Ubah jumlah mana pun, atau centang sebuah baris untuk menghilangkannya dari slip gaji ini. Ketika karyawan memiliki loss of pay, blok **Salary Adjustments** dengan baris loss of pay muncul di samping potongan; slip gaji ini tidak memilikinya. Gunakan **Add a line to this payslip** untuk pendapatan atau potongan satu kali. Pita pratinjau menampilkan gross pay, taxable gross, total deductions, dan net pay baru sebelum Anda menyimpan, dan **How The Income Tax Is Worked Out** membuka perhitungan untuk angka-angka baru. Gaji pokok dan loss of pay bergerak berlawanan, karena loss of pay diambil dari gaji pokok.

## **Slip gaji CTC Down**

Pada slip gaji CTC Down yang hasilnya di bawah CTC, halaman menjelaskan alasannya dan menyebutkan penyebab selisihnya.
