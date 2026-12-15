# **Payroll**

Modul Payroll mengubah kontrak, kehadiran, dan cuti menjadi slip gaji. Anda mengatur apa yang diterima dan apa yang dipotong dari setiap orang (komponen **components**), mengelompokkannya ke dalam **struktur gaji**, menjalankan payroll untuk suatu periode sebagai **batch**, meninjau hasilnya, dan menandai batch sebagai dibayar. Pinjaman, reimbursement, encashment, dan pajak penghasilan ikut ke dalam slip gaji yang sama. Buka dari **Payroll** di sidebar.

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0. Tangkapan layar berasal dari perusahaan demo, "Lakeside Works Inc.", dengan 35 karyawan, tiga struktur gaji, empat aturan pajak penghasilan, dan batch payroll dari Agustus hingga Desember 2026 (Agustus hingga Oktober dibayar, November dalam peninjauan). Pemeriksaan perilaku sebelumnya dilakukan pada salinan uji terpisah dengan 200 karyawan; jika suatu pernyataan bertumpu pada salinan itu, atau dibaca dari kode produk tetapi tidak dijalankan, teksnya menyebutkan hal itu. Uang menampilkan `$` sebelum angka pada demo; pada salinan uji sebelumnya simbolnya berada setelahnya, yang merupakan pengaturan mata uang, bukan kesalahan.
:::

## **Apa yang baru di 2.4.0**

Jika Anda menggunakan versi lama, berikut perubahan yang akan Anda perhatikan lebih dulu.

- **Payroll berjalan sebagai batch.** Payroll dijalankan melalui wizard tiga langkah (Select Employees, Review & Regularize, Generate) dan setiap run disimpan sebagai **batch** dengan statusnya sendiri.
- **Struktur gaji memiliki dua mode.** *Gross Up* menambahkan tunjangan di atas upah. *CTC Down* membagi upah di antara komponen.
- **Komponen dibangun dalam formulir tiga langkah** (Basics, Amount, Applies to) dan dapat dimuat dari **library** komponen siap pakai.
- **Tab System Defaults** (disebut *Always Applied* pada build yang pertama kami uji) mencantumkan sebelas item gaji bawaan, seperti pinjaman, reimbursement, dan penalti, serta memungkinkan Anda memilih bagaimana masing-masing dikenakan pajak.
- **Arrears & Recovery** mencatat back pay dan pengembalian gaji, dengan impor Excel.
- **Tax pack.** Aturan pajak penghasilan untuk India, AS, dan Inggris dapat dimuat dalam satu langkah, termasuk potongan standar, rebate, dan cess.
- **Slip gaji menunjukkan perhitungannya.** Panel Tax Working menjelaskan cara pajak penghasilan dihitung, baris per baris.
- **Periode gaji diatur per perusahaan**, dengan opsi pembuatan slip gaji otomatis.
- **Generasi lebih cepat.** Slip gaji dibangun dalam irisan paralel dengan dialog kemajuan.
- **Rumus pajak Python mati secara default.** Membuat atau mengeditnya memerlukan `HORILLA_ALLOW_PYTHON_TAX_FORMULAS=True` di berkas `.env`.

## **Bagaimana modul ini tersusun**

Buka **Payroll** di sidebar. Submenu-nya adalah:

| Submenu | Untuk apa | Kebutuhan |
|---|---|---|
| Dashboard | Grafik biaya, pipeline, dan kontribusi | Izin *view contract* |
| Payslips | Slip gaji dan batch, dan tombol Generate | Terlihat oleh semua orang; Anda hanya melihat apa yang boleh Anda lihat |
| Loans & Salary Advances | Pinjaman, uang muka, dan denda | *View loan account* |
| Encashments & Reimbursements | Klaim pengeluaran dan permintaan encashment | Terlihat oleh semua orang |
| Contracts | Kontrak setiap karyawan | *View contract* |
| Income Tax | Status pelaporan dan bracket pajak | *View filing status* |
| Configuration | Struktur gaji, tunjangan, potongan, dan lainnya | Izin pengaturan periode gaji |

Beberapa istilah dipakai di seluruh modul:

- **Contract** menyimpan upah, frekuensi gaji, status pelaporan, dan struktur gaji karyawan. Slip gaji dihitung dari kontrak aktif.
- **Component** adalah satu baris pada slip gaji: tunjangan (pendapatan) atau potongan.
- **Salary structure** adalah kumpulan komponen bernama.
- **Batch** (atau pay run) adalah kumpulan slip gaji untuk satu periode.
- **Gross pay** adalah gaji pokok ditambah tunjangan. **Net pay** adalah gross pay dikurangi potongan dan pajak.

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [Payroll Dashboard](/hr-id/functional/v2/payroll/dashboard) | **Payroll → Dashboard** | Biaya payroll, pipeline slip gaji, dan grafik kontribusi |
| [Contracts](/hr-id/functional/v2/payroll/contracts) | **Payroll → Contracts** | Syarat gaji setiap orang |
| [Run Payroll](/hr-id/functional/v2/payroll/run-payroll) | **Payroll → Payslips → Generate** | Wizard tiga langkah yang membuat batch slip gaji |
| [Payslips and Batches](/hr-id/functional/v2/payroll/payslips) | **Payroll → Payslips** | Slip gaji, batch, status, dan mengedit slip gaji |
| [Loans & Salary Advances](/hr-id/functional/v2/payroll/loans) | **Payroll → Loans & Salary Advances** | Pinjaman, uang muka, dan denda yang dibayar lewat slip gaji |
| [Encashments & Reimbursements](/hr-id/functional/v2/payroll/reimbursements) | **Payroll → Encashments & Reimbursements** | Klaim pengeluaran, encashment cuti dan poin bonus |
| [Income Tax](/hr-id/functional/v2/payroll/income-tax) | **Payroll → Income Tax** | Status pelaporan, bracket pajak, dan tax pack negara |
| [Payroll Configuration](/hr-id/functional/v2/payroll/configuration) | **Payroll → Configuration** | Struktur gaji, tunjangan, potongan, system defaults, arrears, dan periode gaji |
| [Contributions](/hr-id/functional/v2/payroll/contributions) | `/payroll/contributions/` (tidak di sidebar) | Apa yang dipotong dan apa yang harus dibayar pemberi kerja |
| [Frequently Asked Questions](/hr-id/functional/v2/payroll/faq) | | Jawaban singkat untuk pertanyaan umum tentang payroll |

## **Siapa dapat melakukan apa**

| Aksi | Kebutuhan |
|---|---|
| Membuka dashboard dan kontrak | *View contract* |
| Membuat atau mengubah kontrak | *Add* atau *change contract* |
| Melihat pinjaman | *View loan account* |
| Membuka Income Tax | *View filing status* |
| Membuka Configuration | Izin pengaturan periode gaji |
| Mengubah pengaturan encashment | *Change encashment general settings* |

Karyawan dapat melihat slip gaji, permintaan, dan reimbursement mereka sendiri tanpa izin-izin ini.
