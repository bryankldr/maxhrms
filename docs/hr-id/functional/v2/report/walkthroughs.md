# **Walkthrough Laporan**

Lima laporan dijalankan dari awal hingga selesai: Turnover (All Exits), Workforce Composition, Attendance Summary, Labor Cost Summary, dan Recruitment Funnel.

Lima laporan, satu atau dua dari setiap sudut katalog, dijalankan di workspace demo. Semua angka adalah sebagaimana pada 3 Desember 2026.

## **Turnover (All Exits)**

**Apa yang dijawab:** berapa banyak orang bergabung dan keluar belakangan ini, dan siapa mereka.

**Buka.** Ketik `/report/standard/turnover-attrition/` setelah alamat MAX HRMS Anda.

**Baca judulnya.** Ia menyatakan **Rolling 6 months** dengan tanggalnya, di sini 1 Juli hingga 3 Desember 2026, dan catatan kuning: *Fixed rolling 6-month window. This report ignores the selected start date so the turnover rate stays comparable between runs.* Jadi mengubah periode tidak mengubah jendela laporan ini.

**Baca lima kartunya.**

![Laporan Turnover dengan judul, Filter, Actions, catatan, dan lima kartu](media/report-page-turnover.png)

1. Judul laporan
2. Filter
3. Actions
4. Judul perusahaan dan deskripsi
5. Catatan tentang jendela tetap
6. Lima kartunya

| Kartu | Yang ditampilkan | Artinya |
|---|---|---|
| Turnover rate (6m) | 8.6% | Exits dibagi headcount akhir bulan rata-rata |
| Exits (6m) | 3 | Orang yang keluar dalam jendela. Klik untuk melihat siapa. |
| Hires (6m) | 1 | Orang yang bergabung dalam jendela. Klik untuk melihat siapa. |
| Net change | -2 | Hires dikurangi exits |
| First-year exits | 0 | Exits dengan masa kerja satu tahun atau kurang |

**Gulir ke bawah.** **Hires vs exits** memiliki satu pasang kolom untuk setiap bulan (hijau untuk hires, merah untuk exits). **Exits by department** merangking departemen. **Month by month** adalah data yang sama dalam bentuk tabel.

![Grafik Hires vs exits, Exits by department, dan tabel Month by month](media/report-turnover-charts.png)

1. Grafik Hires vs exits
2. Daftar Exits by department
3. Tabel Month by month

Di workspace demo ada dua exits pada Oktober 2026, dan satu hire serta satu exit pada November. Ketiga exits berada di People, Sales, dan Engineering, masing-masing satu.

**Klik angka.** Klik kartu **Exits (6m)**, atau kolom merah, atau departemen. Panel terbuka di bagian bawah halaman.

![Panel yang mencantumkan tiga orang yang keluar, dengan departemen, tanggal exit, masa kerja, dan sumber](media/report-turnover-drill.png)

1. Daftar orangnya
2. Tombol tutupnya
3. Tautan Open orang pertama

Panel mencantumkan setiap orang dengan departemen, **exit date**, **tenure (years)**, dan **source**. Sumber memberi tahu Anda di mana MAX HRMS menemukan exit: pengunduran diri yang disetujui, catatan offboarding (*Offboarding (archived)*), atau karyawan nonaktif yang kontraknya berakhir (*inactive_contract_end*), yang merupakan *inactive fallback* dalam deskripsi. **Open** membawa Anda ke profil orangnya. Tutup panel dengan silang.

**Perlu diketahui.** Deskripsi menyatakan *no voluntary split*: laporan tidak dapat membedakan pengunduran diri dari pemutusan. **Filter** tetap memungkinkan Anda mempersempit menurut departemen, jabatan, dan sebagainya.

## **Workforce Composition**

**Apa yang dijawab:** berapa banyak orang bekerja di sini dan bagaimana terbagi menurut departemen, tipe karyawan, dan pekerjaan.

**Buka dan atur periode.** Ketik `/report/standard/workforce-composition/`. Klik **Filter**, atur **Period** ke **Last 90 days**, dan **Compare** ke **Prior period**, lalu klik **Apply**.

**Baca baris periodenya.** Ia menamai *2026-09-05 to 2026-12-03* sebagai periode dan *2026-06-07 to 2026-09-04* sebagai periode sebelumnya.

**Baca kartunya.** Empat kartu (lihat tangkapan layar di [Halaman laporan sekilas](/hr-id/functional/v2/report/open-a-report#the-report-page-at-a-glance)) membaca **Headcount 35**, **FTE (proxy) 31**, **Departments 5**, dan **Job positions 10**. Di bawah masing-masing ada *Prior* dan perubahannya. Keempatnya tidak berubah di workspace demo, sehingga setiap perubahan membaca 0 (0.0%). **FTE (proxy)** menghitung staf paruh waktu dan magang sebagai bagian dari seseorang, sehingga lebih rendah dari headcount.

**Baca grafiknya.** **Headcount by Department** menampilkan Engineering, Sales, Design, People, dan Finance, masing-masing dengan batang abu-abu untuk periode sebelumnya. **By Employee Type** adalah grafik cincin Full-time, Intern, Part-time, dan Contractor.

**Buka tabel detailnya.** Gulir ke **Detail data**. Ini adalah tabel **Dimension**, **Value**, dan **Count**, 23 baris panjangnya. Ia dimulai dengan departemen (Engineering 14, Sales 8, Design 5, People 5, Finance 3) dan berlanjut dengan jabatan (Developer 13, Sales Executive 7, Designer 5, dan sebagainya) serta pembagian lainnya.

![Tabel detail dengan judulnya dan satu baris yang dapat diklik](media/report-workforce-detail.png)

1. Judul Detail data
2. Tabelnya
3. Baris yang dapat diklik

**Klik baris.** Klik baris **Department: Finance**. Jendela terbuka.

![Jendela Employees in Finance dengan tiga orang](media/report-workforce-drilldown.png)

1. Judul jendelanya
2. Jumlah barisnya
3. Daftar karyawannya
4. Close

Ia berbunyi **Employees in Finance** dan mencantumkan tiga baris: Ben Walsh (LW-0030, Accountant), Nicole Howard (LW-0029, Accountant), dan Tom Becker (LW-0008, Finance Manager), masing-masing dengan badge id, departemen, dan jabatan. Jumlahnya cocok dengan baris Finance. Tutup jendela dengan **Close**.

## **Attendance Summary**

**Apa yang dijawab:** berapa banyak hari orang hadir, seberapa sering mereka terlambat, dan berapa banyak lembur yang bekerja.

**Buka dan atur periode.** Ketik `/report/standard/attendance-summary/`. Atur **Period** ke **Last 90 days** dan klik **Apply**. Default, Bulan ini, hampir kosong pada 3 Desember.

**Baca kartu, grafik, dan tabelnya.**

![Kartu Attendance Summary, grafik departemen, dan tabelnya](media/report-attendance-summary.png)

1. Key metrics
2. Grafik Attendance Records by Department
3. Tabel departemennya

| Kartu | Yang ditampilkan |
|---|---|
| Active headcount | 35 |
| Present employee-days | 1755 (setiap karyawan dihitung sekali untuk setiap hari) |
| Late comes | 5 |
| OT hours | 1137 (jumlah lemburnya) |

Tabel mengulang angka menurut departemen: misalnya Engineering memiliki 14 karyawan, 686 catatan kehadiran, dan 436.3 jam lembur, dan Finance memiliki 3 karyawan, 145 catatan, dan 96.5 jam. Catatan dalam lima baris berjumlah 1755 pada kartu, dan jam lembur sekitar 1137. Laporan ini tidak memiliki klik-telusur ke orang.

## **Labor Cost Summary (Payroll)**

**Apa yang dijawab:** apa yang dibayarkan perusahaan dalam suatu periode, dan di mana.

**Buka dan atur periode.** Ketik `/report/standard/labor-cost-summary/`. Anda memerlukan *view payslip*. Atur **Period** ke **Last 90 days** dan klik **Apply**.

**Baca kartu dan grafiknya.**

![Kartu Labor Cost Summary dan dua grafiknya](media/report-labor-cost.png)

1. Key metrics
2. Grafik Labor Cost Trend
3. Grafik Gross by Department

| Kartu | Yang ditampilkan |
|---|---|
| Gross pay | 1050764.13 |
| Net pay | 737277.22 |
| Deductions | 313486.95 |
| Gross (employer cost proxy) | 1050764.13 (gross mewakili biaya perusahaan sampai kontribusi perusahaan dimodelkan) |

**Labor Cost Trend** memetakan gross dan net per bulan. **Gross by Department** menunjukkan Engineering jauh di depan Sales, Design, People, dan Finance. Tabel detail mencantumkan, untuk setiap departemen, **Gross**, **Deductions**, **Net**, dan jumlah **Payslips** (Engineering: 476637 gross, 144761.14 deductions, 331875.89 net, 40 payslips).

**Perlu diketahui.** Jumlah tidak memiliki tanda mata uang dan pemisah ribuan, dan kedua grafik menggunakan format angka berbeda pada sumbunya. Begitulah 2.4.0 menampilkannya. **Payslip Register**, laporan payroll lain dengan baris bernama, bersifat rahasia: anggap barisnya hanya untuk tim payroll. Kami tidak mengunduh laporan ini.

## **Recruitment Funnel (Talent)**

**Apa yang dijawab:** berapa banyak kandidat di setiap tahap dan dari mana mereka berasal.

**Buka dan atur periode.** Ketik `/report/standard/recruitment-funnel/`. Anda memerlukan *view recruitment*. Atur **Period** ke **All time** dan klik **Apply**. Data rekrutmen di workspace demo lebih tua dari periode default, sehingga Bulan ini akan menampilkan hampir tidak ada apa-apa. Letterhead kemudian berbunyi *All time, Period: 2010-01-01 to 2026-12-03*.

**Baca kartu, grafik, dan tabelnya.**

![Kartu Recruitment Funnel, grafik tahap, cincin sumber, dan tabel detail](media/report-recruitment-funnel.png)

1. Key metrics
2. Grafik Candidates by Stage
3. Cincin Source Mix
4. Tabel detailnya

| Kartu | Yang ditampilkan |
|---|---|
| Candidates | 47 |
| Hired | 5 |
| Hired / candidates | 10.6% (snapshot, bukan jalur melalui tahap) |
| Open requisitions | 3 |

**Candidates by Stage (snapshot)** menghitung kandidat yang sekarang berada di setiap tahap: Rejected Candidates 17, Applied 7, Onsite 5, Technical interview 5, Screen 5, Hired 5, dan Offer 3. Jumlahnya berjumlah 47. **Source Mix** membagi kandidat menjadi Referral, Application Form, dan Inside Software, dengan tidak ada yang dihitung dua kali. Tabel detail mencantumkan setiap tahap, tipenya, dan jumlahnya, 10 baris keseluruhan. Kode produk memungkinkan Anda mengklik baris untuk melihat kandidat di baliknya; kami tidak mencobanya.

**Perlu diketahui.** Deskripsi memperingatkan bahwa laporan ini *not sequential conversion*. Kandidat dihitung pada tahap mereka hari ini, sehingga 10.6% adalah Hired dibagi Candidates, bukan tarif berpindah dari satu tahap ke berikutnya.
