# **34 Laporan**

Setiap laporan di katalog, dalam lima grup, dengan apa yang ditampilkannya dan nama kartu-kartu di bagian atas masing-masing.

Tabel di bawah mencantumkan setiap laporan di katalog, dalam urutan grupnya. **Address ending** adalah bagian terakhir alamat laporan, digunakan di [Buka laporan di halamannya sendiri](/hr-id/functional/v2/report/open-a-report). **Key figures** adalah nama kartu-kartu di bagian atas setiap laporan. Nama laporan, deskripsi, dan nama kartu diperiksa terhadap daftar laporan dalam kode produk, dan jumlah laporan dalam setiap grup (9, 6, 7, 8, dan 4) cocok dengan katalog di workspace demo. Kami membuka lima laporan di workspace demo dan menjalankannya (lihat [Walkthrough laporan](/hr-id/functional/v2/report/walkthroughs)); untuk sisanya, nama kartu berasal dari kode produk.

Beberapa laporan membawa peringatan dalam deskripsinya sendiri, seperti *no voluntary split* atau *a proxy*. Baca deskripsinya sebelum mengutip angka ke luar perusahaan.

## **Workforce**

Kesembilan semuanya memerlukan *view employee*.

| Laporan | Address ending | Apa yang ditampilkan | Key figures |
|---|---|---|---|
| Workforce Composition | `workforce-composition` | Headcount dan bagaimana terbagi menurut departemen, tipe karyawan, jabatan, dan lokasi. Klik baris tabel detail untuk melihat orang-orangnya. | Headcount, FTE (proxy), Departments, Job positions |
| Diversity Snapshot | `diversity-snapshot` | Gender dan kelompok usia, plus komposisi kepemimpinan. Deskripsinya berbunyi *authorized roles only*; dalam kode produk satu-satunya gerbang adalah *view employee*. | Headcount, Male %, Female %, Other / unspecified % |
| Tenure & Longevity | `tenure-longevity` | Rata-rata masa kerja dan kelompok masa kerja menurut departemen. | Avg tenure (yrs), With joining date, Under 1 year, 10+ years |
| Turnover (All Exits) | `turnover-attrition` | Hires dibandingkan semua exits dalam enam bulan bergulir, dengan tingkat turnover dan exits tahun pertama. Tata letak sendiri. Klik kartu, kolom, atau departemen untuk melihat orang-orangnya. | Turnover rate (6m), Exits (6m), Hires (6m), Net change, First-year exits |
| Joiners & Leavers | `joiners-leavers` | Siapa yang bergabung dan siapa yang keluar dalam periode, dengan sumber exit, perubahan bersih, dan tren headcount akhir bulan. Klik untuk melihat orang-orangnya. | Joiners, Leavers, Net change, Closing HC (proxy) |
| Span of Control | `span-of-control` | Manajer, rata-rata jumlah bawahan langsung, dan rasio manajer-terhadap-headcount. | Managers, Avg span, Manager ratio, Active headcount |
| Headcount Bridge | `headcount-bridge` | Headcount awal ditambah joiners dikurangi leavers sama dengan headcount akhir. | Opening, Joiners, Leavers, Closing (bridge) |
| Exit Analysis | `exit-analysis` | Exits menurut sumber, departemen, dan masa kerja saat keluar. Belum ada pemisahan sukarela atau tidak sukarela. Klik untuk melihat orang-orangnya. | Exits, Exit sources, Top source, Departments |
| New-Hire 90-Day Attrition | `new-hire-90-day-attrition` | Bagian dari joiners periode yang keluar dalam 90 hari sejak bergabung. Klik untuk melihat orang-orangnya. | 90-day attrition, Cohort joiners, Early exits, Retained past 90d (proxy) |

## **Time & Leave**

| Laporan | Address ending | Apa yang ditampilkan | Key figures |
|---|---|---|---|
| Attendance Summary | `attendance-summary` | Hari hadir, keterlambatan, dan lembur, dengan rincian departemen. Memerlukan *view attendance*. | Active headcount, Present employee-days, Late comes, OT hours |
| Absenteeism Rate | `absenteeism-rate` | Ketidakhadiran tidak terjadwal dibandingkan hari orang diharapkan bekerja. Hari libur dan cuti perusahaan dikeluarkan, dan cuti yang disetujui tidak dihitung sebagai ketidakhadiran. Memerlukan *view attendance*. Lihat catatan di bawah [Apa yang baru dalam 2.4.0](/hr-id/functional/v2/report#what-is-new-in-2-4-0) untuk perubahan setelah 2.4.0. | Latest month rate, 6-month avg, Active headcount, Absent days (latest) |
| Overtime Analysis | `overtime-analysis` | Jam lembur menurut departemen. Nama karyawan individual hanya ditampilkan ketika alamat diakhiri `?include_names=1` dan orangnya dapat mengubah kehadiran (dibaca dari kode produk; kami tidak menjalankannya). Memerlukan *view attendance*. Klik untuk melihat orang-orangnya. | Total OT hours, Approved OT hours, Employees with OT, Departments, Top 5 share, Top 10 share |
| Leave Planning (Used vs Entitlement) | `leave-utilization` | Hari cuti yang disetujui dalam periode dibandingkan hak cuti saat ini. Ini adalah rasio perencanaan, bukan pesan untuk karyawan individual. Memerlukan *view leave request*. | Period used / entitlement, Days used (period), Entitlement snapshot, Leave types |
| Open Leave Balance (Days) | `leave-liability` | Cuti yang masih terbuka, dalam hari (tersedia ditambah dibawa ke depan), menurut jenis dan departemen cuti. Ini dalam hari, bukan uang. Memerlukan *view leave request*. Klik untuk melihat orang-orangnya. | Open balance (days), Leave types, Departments, Employees with leave |
| Unscheduled Absence | `unscheduled-absence` | Ketidakhadiran tidak terjadwal untuk periode, sadar kalender. Memerlukan *view attendance*. | Unscheduled absence rate, Absent days, Expected days, Approved leave days |

## **Payroll**

Ketujuhnya memerlukan *view payslip*, atau izin tambahan yang disebutkan dalam tabel di [Di mana Laporan berada dan siapa yang melihatnya](/hr-id/functional/v2/report#where-reports-is-and-who-sees-it). Jumlah pada laporan ini ditampilkan sebagai angka biasa, tanpa tanda mata uang atau pemisah ribuan.

| Laporan | Address ending | Apa yang ditampilkan | Key figures |
|---|---|---|---|
| Labor Cost Summary | `labor-cost-summary` | Gross, net, dan potongan menurut departemen, dengan tren bulanan. Biaya perusahaan adalah gaji kotor sampai kontribusi perusahaan dimodelkan. | Gross pay, Net pay, Deductions, Gross (employer cost proxy) |
| Cost Composition | `cost-composition` | Bagaimana tunjangan dan potongan tersusun, menurut komponen gaji. | Allowances total, Deductions total, Allowance components, Deduction components |
| Payroll Headcount Cost | `payroll-headcount-cost` | Biaya kotor per karyawan aktif dan gaji rata-rata, menurut departemen. | Cost per head (proxy), Avg net pay, Active headcount, Total gross |
| Payslip Register | `payslip-register` | Daftar rahasia payslip periode tersebut. Anggap baris gaji bernama hanya untuk tim payroll. Klik untuk melihat barisnya. | Payslips, Gross total, Net total, Shown rows |
| Payroll Readiness | `payroll-readiness` | Karyawan aktif yang tidak dapat dibayar: tanpa detail bank, atau tanpa kontrak aktif. Laporan kosong adalah kabar baik. | Cannot be paid, Missing bank details, No active contract, Ready to pay |
| Loan & Advance Ledger | `loan-advance-ledger` | Pinjaman dan uang muka tertunggak: jumlah yang dikeluarkan, yang dipulihkan, dan sisanya. | Outstanding balance, Total issued, Running accounts, Accounts |
| Reimbursement Register | `reimbursement-register` | Klaim reimbursement dan encashment menurut tipe dan status, dengan jumlah yang masih tertunda sebelum run payroll ditutup. | Pending amount, Claims, Total claimed, Approved |

## **Talent**

Ketujuh laporan rekrutmen memerlukan *view recruitment*.

| Laporan | Address ending | Apa yang ditampilkan | Key figures |
|---|---|---|---|
| Recruitment Funnel | `recruitment-funnel` | Kandidat di setiap tahap dalam periode (snapshot, bukan jalur dari satu tahap ke berikutnya) dan dari mana mereka berasal. Klik untuk melihat kandidatnya. | Candidates, Hired, Hired / candidates, Open requisitions |
| Time to Hire / Fill | `time-to-hire` | Rata-rata dan median hari dari aplikasi hingga bergabung, dan berapa lama lowongan terbuka telah menunggu. | Avg days to hire, Median days to hire, Hires measured, Oldest open (days) |
| Offer & Acceptance | `offer-acceptance` | Surat penawaran menurut status dan tingkat penerimaan. | Offers touched, Accepted / joined, Rejected, Acceptance rate |
| Onboarding Progress | `onboarding-progress` | Penyelesaian tahap dan tugas untuk kandidat yang memulai onboarding dalam periode. | Onboardees (period), Task completion, Total tasks, Stages tracked |
| Objective & KR Health | `performance-distribution` | Status dan kemajuan objective dan key result. Ini bukan kurva rating. Memerlukan *view objective*. | Objectives, Key results, On track, Behind / at risk |
| Pipeline Aging | `pipeline-aging` | Berapa lama kandidat terbuka telah menunggu sejak melamar, menurut tahap. | Open candidates, Stale 31+ days, Avg age (days), Stages |
| Source Quality | `source-quality` | Tingkat perekrutan menurut sumber kandidat. Referral dihitung pertama, sehingga tidak ada yang dihitung dua kali. | Sources, Best source, Candidates, Hired |
| Quality of Hire (90-day retention) | `quality-of-hire` | Berapa banyak dari hires periode yang masih ada setelah 90 hari. Ini bukan skor performa. | 90-day retention, Hires measured, Retained, Early exits |

## **Compliance**

| Laporan | Address ending | Apa yang ditampilkan | Key figures |
|---|---|---|---|
| Asset Register | `asset-register` | Aset menurut status dan berapa lama setiap aset yang ditugaskan telah dipegang. Berguna sebagai pemeriksaan pemulihan offboarding. | Assets tracked, Currently assigned, Held over 180 days, In use |
| Audit Activity | `audit-activity` | Volume log audit global menurut aksi dan model. Tidak dibatasi pada satu perusahaan. | Log entries, Models touched, Action types, Deletes |
| Contracts & Document Expiry | `visa-contract-expiry` | Kontrak yang akan berakhir dan dokumen dengan tanggal kedaluwarsa. MAX HRMS menebak *visa-like* dari judul dokumen, sehingga bukan register visa hukum. | Contracts ending, Visa-like documents, Other expiring documents, Rows listed |
| Document Expiry Aging | `document-expiry-aging` | Kedaluwarsa dokumen yang lewat dan mendekati dalam kelompok usia, dengan pandangan 90 hari ke depan. | Items tracked, Overdue, Due ≤30 days, Listed below |

Dua nama laporan lama masih berfungsi jika Anda memilikinya di bookmark atau jadwal tersimpan lama: `ot-concentration` membuka Overtime Analysis dan `document-expiry` membuka Document Expiry Aging (dibaca dari kode produk; kami tidak menjalankannya).
