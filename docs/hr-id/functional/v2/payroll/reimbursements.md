# **Pencairan & Reimbursement**

Halaman ini menangani pembayaran yang bukan gaji reguler: reimbursement biaya, serta pencairan cuti atau poin bonus. Buka melalui **Penggajian → Encashments & Reimbursements**.

Buka **Penggajian → Encashments & Reimbursements**.

![Daftar reimbursement dengan tiga tab, chip status, serta tombol setujui dan tolak](media/reimbursements-list.png)

1. Tab-nya
2. Cari, filter, dan Create
3. Chip status
4. Aksi-aksinya

Ada tiga tab, masing-masing dengan tombol setujui dan tolak yang sama: **Reimbursements**, **Leave Encashments**, dan **Bonus Encashments**. Di data demo ketiganya berisi 13, 3, dan 2 permintaan. Statusnya adalah **Requested**, **Approved**, dan **Rejected**; empat reimbursement masih menunggu keputusan. Ikon komentar memungkinkan Anda menambahkan catatan pada permintaan.

![Formulir permintaan reimbursement](media/reimbursement-form.png)

1. Title dan Employee
2. Allowance On date
3. Attachments
4. Amount
5. Description
6. Simpan

**Reimbursement** adalah klaim biaya dengan lampiran. Ketika disetujui, ia ditambahkan ke slip gaji untuk tanggal *Allowance On*.

![Formulir permintaan Leave Encashment dengan tabel saldo cuti](media/leave-encashment-form.png)

1. Title dan Employee
2. Allowance On dan Leave Type
3. Available Days dan Carry Forward Days
4. Description
5. Saldo cuti
6. Simpan

**Leave encashment** mengubah hari cuti yang tidak digunakan menjadi uang. Setelah karyawan dipilih, formulir mengisi jenis cuti dan menampilkan tabel hari yang tersedia serta hari yang dibawa (carry-forward) milik karyawan (pada tangkapan layar, Daniel Okafor memiliki 24 hari Executive Leave dan tidak ada yang dibawa). Tabel saldo dapat memerlukan beberapa detik untuk muncul setelah Anda memilih karyawan, jadi tunggu hingga muncul sebelum mengisi bagian lainnya. **Bonus encashment** mengubah poin bonus menjadi uang dan menampilkan poin yang tersedia milik karyawan di bagian atas formulir.

Saat persetujuan, MAX HRMS memeriksa saldonya. Jika karyawan tidak memiliki cukup hari cuti atau poin, permintaan kembali ke *Requested* dengan pesan singkat alih-alih disetujui. Ketika berhasil, jumlahnya dibayarkan pada slip gaji untuk tanggal tersebut dan hari atau poinnya dikurangi dari saldo.

Tarif per hari cuti dan per poin bonus diatur di [Pengaturan yang memengaruhi penggajian](/hr-id/functional/v2/payroll/reimbursements#settings-that-affect-payroll).

## **Pengaturan yang memengaruhi penggajian**

Pengaturan-pengaturan ini berada di **Settings**, bukan di menu Penggajian.

![Encashment Settings dengan unit bonus dan cuti serta saklar kelayakan](media/settings-encashment.png)

1. Bonus Unit
2. Leave Unit
3. Enable Leave Encashment
4. Apply to all employees

Buka **Settings → Payroll → Encashment Settings**. Di data demo, Bonus Unit adalah 20 dan Leave Unit adalah 245.

- **Bonus Unit** adalah jumlah yang dibayar untuk setiap poin bonus.
- **Leave Unit** adalah jumlah yang dibayar untuk setiap hari cuti.
- **Enable Leave Encashment** menampilkan atau menyembunyikan pencairan cuti bagi karyawan, dan **Apply to all employees** memilih apakah semua orang dapat menggunakannya.

Simbol mata uang dan posisinya diatur di **Settings → General → System Preferences** dan digunakan pada dashboard, ekspor, dan slip gaji. Hari libur mingguan diatur di **Settings → Organization → Weekly Off Days**.
