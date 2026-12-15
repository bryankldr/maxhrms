# **Dashboard Penggajian**

**Dashboard Penggajian** menampilkan biaya penggajian, sejauh mana setiap slip gaji telah berjalan, pinjaman, dan reimbursement. Buka melalui **Penggajian → Dashboard**. **Customize** mengaktifkan atau menonaktifkan grafik.

Buka **Penggajian → Dashboard**. Halaman terbuka pada bulan lalu. Tangkapan layar di bawah menggunakan **This Year**, karena bulan penuh terakhir (November 2026) belum memiliki slip gaji berbayar dan akan menampilkan angka nol.

![Dashboard penggajian dengan tombol periode, kartu KPI, alur slip gaji, dan tren biaya](media/dashboard-top.png)

1. Tombol periode dan pemilih tanggal
2. Customize
3. Lima kartu KPI
4. Payslip Pipeline
5. Payroll Cost Trend
6. Panel-panel samping

Pilih **Today**, **This Week**, **Last Week**, **This Month**, **Last Month**, atau **This Year**, atau ketik tanggal sendiri. Kartu-kartu menampilkan **Net Payroll**, **Gross Pay**, **Deductions**, **Active Loans** (dengan total utang), dan **Reimbursements** (permintaan yang tertunda). **Payslip Pipeline** menghitung slip gaji per status: Draft, Review, Confirmed, dan Paid. **Payroll Cost Trend** memplot bruto, potongan, dan bersih untuk enam bulan terakhir. Panel di sebelah kanan mencantumkan **Contracts Ending** dalam 60 hari ke depan dan **Active Loans**.

Kartu-kartu uang dan grafik biaya hanya menghitung slip gaji yang sudah bergerak maju. Di data demo, Last Month (November 2026) menampilkan $0 dan 0 slip gaji meskipun 5 slip gaji November berstatus Confirmed, 27 berada di Review, dan 3 berstatus Draft, sementara This Year menampilkan 102 slip gaji berbayar dari Agustus sampai Oktober. Pada salinan lokal sebelumnya, slip gaji Confirmed juga ikut dihitung, sehingga cara aman untuk mengisi grafik adalah dengan menandai batch sebagai Paid. Grafik yang kosong oleh karena itu sering kali hanya berarti belum ada pembayaran.

![Grafik biaya per departemen, reimbursement, pencairan, dan biaya kontribusi](media/dashboard-charts-1.png)

1. Cost by Department
2. Reimbursements by status
3. Reimbursements & Encashments pending by type
4. Contribution Cost

- **Cost by Department** adalah gaji bersih per departemen. Subjudul menunjukkan bulan yang dirujuk grafik.
- **Contribution Cost** menunjukkan porsi karyawan dan pemberi kerja dari setiap komponen kontribusi (Social Security, 401(k), pajak penghasilan Illinois, Medicare, dan lainnya dalam data demo) untuk slip gaji berbayar.

![Donat Payroll Run Progress](media/dashboard-run-progress.png)

1. Payroll Run Progress

*Donat ini menunjukkan berapa banyak karyawan yang belum memiliki slip gaji, atau yang punya slip gaji berstatus Draft, Review, Confirmed, atau Paid untuk periode yang dipilih.*

Klik **Customize** untuk mengaktifkan atau menonaktifkan grafik.

![Panel Customize Dashboard](media/dashboard-customize.png)

1. Daftar grafik dengan saklar
2. Tombol Reset dan Save
