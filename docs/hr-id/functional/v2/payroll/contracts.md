# **Kontrak**

**Kontrak** menyimpan gaji karyawan, frekuensi gaji, status pelaporan (filing status), dan struktur gaji. Slip gaji dihitung berdasarkan kontrak ini. Buka melalui **Penggajian → Kontrak**.

Buka **Penggajian → Kontrak**. Kontrak inilah yang dibaca oleh penggajian. Gaji, frekuensi gaji, filing status, dan struktur gaji semuanya ada di sini, bukan pada data karyawan.

![Daftar kontrak dengan filter, chip status, dan menu status](media/contracts-list.png)

1. Cari, Filter, Actions, dan Create
2. Filter yang aktif
3. Chip status
4. Menu status pada sebuah baris
5. Ikon edit dan hapus

Kolomnya adalah Contract, Employee, Start Date, End Date, Wage Type, Contract wage, Filing Status, Salary Structure, Status, dan Actions. Kontrak berstatus **Draft**, **Active**, **Expired**, atau **Terminated**. Ubah status melalui menu pada baris. Secara default daftar menampilkan kontrak Draft dan Active; chip memfilter berdasarkan status dan panel filter menambahkan frekuensi gaji, filing status, tanggal, serta rentang gaji.

![Menu Actions pada Kontrak dengan Export, Components, dan Delete](media/contracts-actions-menu.png)

1. Tombol Actions
2. Menunya

*Menu ini berisi Export, Components, dan Delete.*

**Components** membuka komponen-komponen gaji untuk kontrak yang dipilih, sehingga Anda dapat menambah atau mengubahnya secara massal.

## **Membuat kontrak**

Klik **Create**.

![Formulir kontrak dengan karyawan, tanggal, gaji, filing status, struktur gaji, dan pengaturan cuti](media/contract-form.png)

1. Status
2. Nama kontrak dan Employee
3. Tanggal mulai dan berakhir
4. Wage Type dan Pay Frequency
5. Bidang-bidang gaji dan filing status
6. Salary Structure
7. Pengaturan loss of pay

| Field | Keterangan |
|---|---|
| Status | Draft, Active, Expired, atau Terminated. |
| Contract | Nama untuk kontrak. |
| Contract start / end date | Tanggal akhir bersifat opsional. |
| Wage Type | Bulanan, harian, atau per jam. |
| Pay Frequency | Mingguan, Bulanan, atau Semi-Monthly. |
| Basic Salary (per month) | Gaji untuk kontrak bulanan. |
| Hourly Wage | Untuk kontrak per jam. |
| Monthly CTC | Digunakan oleh struktur CTC Down. |
| Filing Status | Aturan pajak penghasilan yang berlaku (lihat [Income Tax](/hr-id/functional/v2/payroll/income-tax)). Jika dikosongkan, tidak ada pajak penghasilan yang dihitung. |
| Salary Structure | Paket komponen untuk orang ini. |
| Department, Job Position, Job Role, Shift, Work Type | Opsional, untuk referensi dan filter. |
| Contract Document | Salinan hasil unggah kontrak yang sudah ditandatangani. |
| Take Loss Of Pay Off Basic Pay | Mengurangi gaji pokok sebesar gaji yang tidak dibayar. |
| Calculate Daily Leave Amount | Menghitung gaji satu hari untuk cuti tanpa gaji. |
| Daily Leave Amount From / Divided By | Jumlah yang digunakan dan jumlah hari pembaginya. |
| Loss Of Pay Is Pre-Tax | Apakah jumlah cuti tanpa gaji mengurangi gaji kena pajak. |

Seorang karyawan hanya dapat memiliki satu kontrak aktif. MAX HRMS menolak kontrak kedua dengan pesan "An active contract already exists for this employee." Akhiri atau terminasi kontrak lama terlebih dahulu. Ketika kontrak menjadi aktif, gaji pokoknya juga disalin ke informasi kerja karyawan.
