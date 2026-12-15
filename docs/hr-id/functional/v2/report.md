# **Laporan (Reports)**

Menu **Reports** memiliki dua alat. **Standard Reports** adalah katalog 34 laporan siap pakai, masing-masing dengan angka kunci, grafik, dan tabel. **Explorer** adalah alat pivot di mana Anda menyeret field untuk membangun tabel atau grafik Anda sendiri. Gunakan laporan standar ketika satu sudah menjawab pertanyaan Anda, dan Explorer ketika Anda perlu memotong data suatu modul dengan cara Anda sendiri.

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0. Tangkapan layar berasal dari perusahaan demo, "Lakeside Works Inc.", dengan 35 karyawan. Kami masuk sebagai administrator dan menelusuri halamannya. Kami tidak mengunduh berkas apa pun, mengirim email apa pun, atau menyimpan apa pun, karena demo ini dipakai bersama. Jika sesuatu dibaca dari kode produk dan tidak dijalankan, teksnya menyebutkan hal itu. Jika sesuatu hanya ada di sumber 2 Desember 2026, ia diberi label **After 2.4.0** dan tidak memiliki tangkapan layar. Demo berisi data contoh biasa, sehingga kami memperlebar periode (Last 90 days atau All time) ketika periode default kosong.
:::

## **Apa yang baru di 2.4.0**

Jika Anda menggunakan versi lama, berikut perubahan yang akan Anda perhatikan lebih dulu.

- **Klik pada laporan membuka jendela cetak.** Di katalog, mengklik laporan tidak lagi membuka halaman laporan. Ia membuka jendela di mana Anda memilih periode, melihat pratinjau laporan, dan mengunduhnya sebagai Excel atau PDF. Lihat [Print and download](/hr-id/functional/v2/report/print-and-download).
- **Tanggal diperiksa.** Rentang khusus memerlukan kedua tanggal, dan tanggal akhir tidak boleh sebelum tanggal awal. Tombol unduh tetap abu-abu sampai pratinjau dimuat.
- **Katalog baru.** Laporan dicantumkan dalam grup, dengan kotak centang, bintang, dan lonceng di setiap baris, menu Sort, menu Recent, tampilan tersimpan, dan bilah untuk mengerjakan beberapa laporan sekaligus. Anda dapat beralih ke grid. Lihat [Katalog laporan](/hr-id/functional/v2/report/standard-reports).
- **Turnover (All Exits) memiliki tata letak sendiri.** Ia menampilkan lima kartu, grafik Hires vs exits, daftar Exits by department, dan tabel Month by month. Klik kartu, kolom, atau departemen dan orang-orang di balik angka terbuka di bawah. Lihat [walkthrough Turnover](/hr-id/functional/v2/report/walkthroughs#turnover-all-exits).
- **Tab Schedule untuk jadwal Anda sendiri.** Setiap jadwal dapat diedit, dikirim sekarang, dijeda, atau dihapus, dan dapat dikirim sebagai Excel atau sebagai PDF. Lihat [Tab Schedule](/hr-id/functional/v2/report/audit-and-schedule).
- **Laporan yang tidak boleh Anda lihat tidak disertakan.** Grup tanpa laporan yang boleh Anda lihat tidak ditampilkan sama sekali. Lihat [Di mana Reports berada dan siapa yang melihatnya](/hr-id/functional/v2/report#where-reports-is-and-who-sees-it).
- **Filter tab Audit berfungsi.** Tab ini mencantumkan tampilan, ekspor, dan pengiriman terjadwal, dan dapat difilter menurut aksi, laporan, dan pengguna. Lihat [Tab Audit](/hr-id/functional/v2/report/audit-and-schedule).
- **Gaya tabel baru** pada tabel laporan.
- **Tanggal Explorer mengikuti hari pertama minggu Anda.** Pilihan tanggal relatif (minggu ini, minggu lalu) memulai minggu pada hari yang diatur di pengaturan server (dibaca dari kode produk; kami tidak menjalankannya).

::: info Setelah 2.4.0: hari yang diharapkan mengikuti roster
Pada 2.4.0, **Absenteeism Rate** dan **Unscheduled Absence** menghitung hari orang diharapkan bekerja dari satu kalender perusahaan: Senin hingga Jumat, dengan libur dan cuti perusahaan dikurangi. Sumber 2 Desember 2026 mengubah ini. Roster masing-masing orang digunakan sebagai gantinya: karyawan dengan shift menghitung hari yang menurut rosternya adalah hari kerja, dan karyawan tanpa shift tetap menggunakan Senin hingga Jumat. Orang yang rosternya memberikan Sabtu dan Minggu libur tidak lagi dihitung absen pada hari-hari itu. Ini dibaca dari sumber 2 Desember 2026; belum dijalankan dan tidak memiliki tangkapan layar. Workspace demo masih menggunakan aturan 2.4.0.
:::

## **Di mana Reports berada dan siapa yang melihatnya**

**Reports** berada di bagian bawah sidebar, di bawah Tickets. Buka dan Anda mendapatkan dua halaman:

- **Standard Reports** (katalog dengan tab Browse, Audit, dan Schedule)
- **Explorer** (alat pivot)

Menu **Reports** ditampilkan kepada superuser dan siapa pun yang memegang setidaknya satu izin berikut: *view employee*, *view attendance*, *view leave request*, *view payslip*, *view recruitment*, *view objective*, atau *view asset*. Karyawan biasa tanpa satu pun darinya tidak memiliki menu Reports sama sekali (dibaca dari kode produk; kami tidak menjalankannya).

Melihat menu tidak sama dengan melihat setiap laporan. Setiap laporan memiliki izinnya sendiri. Katalog hanya mencantumkan laporan yang boleh dilihat orang yang masuk, dan grup (seperti Payroll) tanpa laporan yang terlihat tidak disertakan.

| Reports | Izin yang dibutuhkan |
|---|---|
| Sembilan laporan Workforce | *View employee* |
| Attendance Summary, Absenteeism Rate, Overtime Analysis, Unscheduled Absence | *View attendance* |
| Leave Planning, Open Leave Balance | *View leave request* |
| Labor Cost Summary, Cost Composition, Payroll Headcount Cost, Payslip Register | *View payslip* |
| Payroll Readiness | *View payslip* atau *view contract* |
| Loan & Advance Ledger | *View payslip* atau *view loan account* |
| Reimbursement Register | *View payslip* atau *view reimbursement* |
| Tujuh laporan rekrutmen (Recruitment Funnel, Time to Hire / Fill, Offer & Acceptance, Onboarding Progress, Pipeline Aging, Source Quality, Quality of Hire) | *View recruitment* |
| Objective & KR Health | *View objective* |
| Audit Activity | *View employee* atau *view audit tag* |
| Document Expiry Aging | *View employee* atau *view document* |
| Contracts & Document Expiry | *View employee*, *view document*, atau *view contract* |
| Asset Register | *View asset* atau *view employee* |

Superuser melihat semua 34. Tabel ini dibaca dari kode produk. Pada workspace demo kami hanya masuk sebagai administrator, sehingga melihat semua 34 laporan dan tidak menguji daftar yang lebih kecil yang akan didapat peran lain.

Tiga hal lagi menentukan apa yang Anda dapatkan:

- **Perusahaan.** Angka laporan mengikuti perusahaan yang dipilih di bilah atas. Kop laporan dan unduhan menampilkan nama dan alamat perusahaan tersebut.
- **Akses ekspor.** Mengunduh memerlukan lebih dari melihat. Pengaturan **Default Export Access** perusahaan harus aktif, atau orang tersebut memerlukan izin ekspor untuk data di balik laporan (misalnya *export employee* untuk laporan Workforce). Superuser selalu dapat mengunduh (dibaca dari kode produk; kami tidak menjalankannya).
- **Matriks akses (opsional).** Administrator dapat menambahkan aturan di situs admin Django di bawah **Report Access**. Aturan menamai laporan atau kategori utuh (atau semua laporan), opsional grup atau izin, dan mengaktifkan/mematikkan **Can view**, **Can export**, dan **Can subscribe**. Ketika aturan berlaku untuk seseorang, aturan yang menentukan. Ketika tidak ada aturan yang berlaku, izin di tabel di atas yang menentukan. Superuser tidak pernah diblokir (dibaca dari kode produk; kami tidak menjalankannya).

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [Standard Reports](/hr-id/functional/v2/report/standard-reports) | **Reports → Standard Reports** | Katalog: tab, pencarian, urutan, recent, tampilan tersimpan, bilah untuk beberapa laporan, dan lonceng jadwal |
| [The 34 Reports](/hr-id/functional/v2/report/report-list) | **Reports → Standard Reports** | Setiap laporan dengan akhiran alamatnya, apa yang ditampilkannya, dan angka kuncinya |
| [Print and Download](/hr-id/functional/v2/report/print-and-download) | **Reports → Standard Reports → klik laporan** | Jendela cetak: periode, pratinjau langsung, Excel dan PDF |
| [Open and Filter a Report](/hr-id/functional/v2/report/open-a-report) | **/report/standard/ dan akhiran alamat laporan** | Halaman laporan lengkap: filter, perbandingan, grafik, klik-lalu-buka, dan menu Actions |
| [Report Walkthroughs](/hr-id/functional/v2/report/walkthroughs) | **Akhiran alamat laporan** | Lima laporan dari awal hingga akhir, dengan angka nyata |
| [Audit and Schedule](/hr-id/functional/v2/report/audit-and-schedule) | **Reports → Standard Reports → Audit atau Schedule** | Log aktivitas laporan dan laporan terjadwal Anda |
| [Explorer](/hr-id/functional/v2/report/explorer) | **Reports → Explorer** | Tabel pivot dan grafik yang dibangun dari data suatu modul, template, dan batasan |
| [Frequently Asked Questions](/hr-id/functional/v2/report/faq) | | Jawaban singkat untuk pertanyaan umum tentang Reports |

## **Siapa dapat melakukan apa**

| Aksi | Kebutuhan |
|---|---|
| Melihat menu **Reports** | Superuser, atau salah satu *view employee*, *view attendance*, *view leave request*, *view payslip*, *view recruitment*, *view objective*, *view asset* |
| Membuka laporan standar | Izin laporan itu sendiri (lihat [Di mana Reports berada dan siapa yang melihatnya](/hr-id/functional/v2/report#where-reports-is-and-who-sees-it)); matriks akses dapat mengubahnya |
| Menggunakan jendela cetak dan pratinjau | Sama seperti membuka laporan; mengunduh darinya juga memerlukan akses ekspor |
| Mengunduh laporan (Excel, PDF, CSV) | Akses lihat, plus **Default Export Access** aktif untuk perusahaan atau izin ekspor modul; **Can export** matriks akses dapat mematikannya |
| Memberi bintang laporan, menyimpan tampilan, menyimpan filter | Siapa pun yang dapat melihat laporan. Ini bersifat pribadi untuk setiap orang. |
| Menjadwalkan laporan | Akses lihat, dan **Can subscribe** matriks akses jika aturan berlaku. Ketika jadwal berjalan, pemiliknya memerlukan akses lihat dan ekspor. |
| Mengedit, mengirim sekarang, menjeda, atau menghapus jadwal | Hanya orang yang membuatnya |
| Melihat tab **Audit** | Superuser atau *view employee*; ia mencantumkan aktivitas semua orang |
| Membuka Explorer | Salah satu izin modul di atas. Setiap kartu modul memerlukan izinnya sendiri. |
| Mengekspor tabel Explorer | Akses ekspor untuk data modul itu |
| Menyimpan template Explorer | Siapa pun yang dapat membuka explorer. Ia bersifat pribadi untuk orang itu. |
| Menghapus atau menimpa template siap pakai | Tidak ada yang dapat |
| Mengubah matriks akses | Administrator, di situs admin Django di bawah **Report Access** |

Tidak ada izin untuk "Reports" sebagai itu. Apa yang dilihat seseorang adalah jumlah izin untuk setiap modul.
