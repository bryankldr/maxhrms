# **Membuka dan Memfilter Laporan**

Halaman laporan lengkap memiliki filter, perbandingan, grafik, dan klik-telusur ke orang-orang. Ia tidak memiliki tautan di katalog, sehingga halaman ini dimulai dengan cara mencapainya.

Halaman laporan memiliki filter, perbandingan, grafik, tabel detail, dan drill-down. Ini adalah halaman yang berbeda dari jendela cetak, dan katalog tidak menautkannya. Anda membukanya melalui alamat: ketik ini setelah alamat web MAX HRMS Anda dan tekan Enter.

```
/report/standard/<address ending>/
```

Misalnya `/report/standard/turnover-attrition/` membuka Turnover (All Exits) dan `/report/standard/workforce-composition/` membuka Workforce Composition. Akhir alamatnya ada di [Ke-34 laporan](/hr-id/functional/v2/report/report-list). Grafik Hire vs Turnover di dasbor utama juga menautkan ke laporan Turnover. Jika administrator Anda menginginkan tautan menu, bookmark bekerja dengan baik. Breadcrumb halaman menunjukkan akhir alamatnya, misalnya *turnover-attrition*.

::: warning Hati-hati
Kami tidak menemukan tombol di katalog yang menuju ke halaman ini. Jika Anda tidak dapat menemukannya, itulah cara 2.4.0 dibangun. Gunakan alamatnya.
:::

## **Halaman laporan sekilas**

Setiap halaman laporan memiliki bagian yang sama. Ini adalah Workforce Composition dengan periode **90 hari terakhir** dan **Compare: Prior period** diaktifkan.

![Halaman laporan dengan judul, Filter, Actions, baris periode, metrik utama, dan grafik](media/report-workforce-composition.png)

1. Tombol Filter
2. Baris periode
3. Kartu Key metrics
4. Grafik Headcount by Department
5. Grafik By Employee Type

*Bar abu-abu dan garis Prior menunjukkan periode sebelumnya.*

Dari atas ke bawah:

- **Judul** dan, di kanan, **Filter** dan **Actions**.
- **Letterhead.** Nama dan alamat perusahaan, deskripsi laporan, kategorinya, dan baris yang mengeja tanggal yang digunakan. Dengan perbandingan, baris tersebut juga menamai periode sebelumnya.
- **Key metrics.** Sekelompok kartu. Dengan perbandingan, setiap kartu menampilkan *Prior: 35* dan perubahannya.
- **Grafik.** Satu hingga tiga grafik. Arahkan kursor ke batang untuk nilai persisnya.
- **Detail data.** Tabel di balik angka, dengan jumlah baris di sebelah kanannya. Pada laporan yang mendukungnya, baris dapat diklik.

Jika laporan tampak kosong, periode mungkin terlalu pendek. Pilih **90 hari terakhir**, **Tahun lalu**, atau **Sepanjang waktu**.

## **Filter**

Klik **Filter**. Panel terbuka di bawah tombol.

![Panel Filter dengan saved filters, period, compare, employment status, More filters, dan Apply](media/report-filter-panel.png)

1. Saved filters
2. Period
3. Compare
4. Employment status
5. More filters
6. Reset dan Apply
7. Chip yang menunjukkan apa yang diterapkan

| Kontrol | Fungsinya |
|---|---|
| **Saved filters** | Set filter tersimpan Anda sendiri untuk laporan ini. **Load** menerapkan set yang dipilih, **Delete** menghapusnya, dan **Save as…** menyimpan pilihan saat ini dengan nama. |
| **Period** | **Custom range**, **This month**, **Last month**, **Last 30 days**, **Last 90 days**, **Last year**, atau **All time**. *This month* berjalan dari tanggal 1 sampai hari ini. *Last 30 days* dan *Last 90 days* menyertakan hari ini. *Last year* adalah seluruh tahun kalender sebelumnya. Custom range menambahkan kotak **From** dan **To**. |
| **Compare** | **No comparison**, **Prior period** (durasi yang sama tepat sebelumnya), atau **Prior year** (tanggal yang sama setahun sebelumnya). |
| **Employment status** | **Active**, **Inactive**, atau **All**. Dimulai pada Active. |
| **More filters** | Pilihan tambahan, dijelaskan di bawah. |
| **Reset** dan **Apply** | **Apply** memuat ulang laporan dengan pilihan Anda. **Reset** mengembalikan filter ke awalnya. |

Di bawah tombol, **chip** mencantumkan apa yang diterapkan, misalnya *Period preset: This month*. Laporan hanya berubah ketika Anda mengklik **Apply**.

Kami menggunakan kotak periode, perbandingan, dan status karyawan serta **Apply** di workspace demo. Kami membuka **Saved filters** tetapi tidak menggunakan **Load**, **Delete**, atau **Save as…**, sehingga perilakunya berasal dari kode produk. Filter tersimpan bersifat pribadi untuk Anda dan milik satu laporan.

## **More filters**

**More filters** membuka blok kedua. Pilihannya bergantung pada laporan, karena setiap laporan hanya menawarkan filter yang masuk akal untuk datanya.

![Panel Filter dengan More filters terbuka](media/report-filter-more.png)

1. Filter tambahan
2. Hide filters
3. Reset dan Apply

*Ini adalah laporan Turnover; pilihannya Department, Job position, Job role, Employee type, Work type, Shift, Company, Location, Gender, dan Reporting manager.*

| Laporan | Filter tambahan |
|---|---|
| Laporan workforce dan Span of Control | Department, Job position, Job role, Employee type, Work type, Shift, Company, Location, Gender, Reporting manager |
| Laporan kehadiran | Department, Job position, Work type, Shift, Company, Gender |
| Laporan cuti | Department, Job position, Company, Gender, dan Leave type (Leave Planning juga memiliki Leave status) |
| Laporan payroll | Department, Job position, Employee type, Company, Gender, Payslip status |
| Laporan rekrutmen | Department, Job position, Company, Gender, Recruitment, Source, Offer letter status |
| Onboarding Progress | Company, Recruitment |
| Objective & KR Health | Department, Company, Gender, Reporting manager |
| Laporan kepatuhan | Department, Company (Audit Activity: Company saja) |

Tabel ini dibaca dari kode produk. Kami hanya membuka **More filters** pada laporan Turnover.

## **Bandingkan dengan periode sebelumnya**

Pilih **Prior period** atau **Prior year** di **Compare** dan klik **Apply**. Setiap kartu kemudian menampilkan nilai sebelumnya dan perubahannya, dan grafik menambahkan seri abu-abu untuk periode sebelumnya. Baris letterhead menamai tanggal periode sebelumnya, misalnya *Prior period: 2026-06-07 to 2026-09-04* ketika periode adalah 90 hari hingga 3 Desember. Anda dapat melihat ini pada tangkapan layar Workforce Composition di atas dan dalam [walkthrough](/hr-id/functional/v2/report/walkthroughs#workforce-composition)-nya.

## **Klik untuk melihat orang-orangnya**

Pada sembilan laporan, sebuah angka bukan akhir jalan: Anda dapat mengkliknya dan melihat siapa yang di baliknya. Ini adalah Workforce Composition, Turnover (All Exits), Joiners & Leavers, Exit Analysis, New-Hire 90-Day Attrition, Overtime Analysis, Open Leave Balance (Days), Payslip Register, dan Recruitment Funnel.

- Pada kebanyakannya, klik baris tabel **Detail data** (atau batang pada grafik). Jendela terbuka dengan orang atau catatan di baliknya, seperti *Employees in Finance*, dengan tombol **Close**.
- Pada Turnover (All Exits), panel terbuka di bagian bawah halaman sebagai gantinya. Lihat [walkthrough Turnover](/hr-id/functional/v2/report/walkthroughs#turnover-all-exits).

Kami mencoba jendela pada Workforce Composition dan panel pada Turnover. Tujuh lainnya tidak diklik; mereka tercantum dari kode produk.

## **Menu Actions**

**Actions** adalah tombol kedua di kanan atas halaman.

![Menu Actions dengan Favorited, Schedule, Open in Explorer, dan tiga pilihan ekspor](media/report-actions-menu.png)

1. Tombol Actions
2. Menunya

| Pilihan | Fungsinya |
|---|---|
| **Favorite** / **Favorited** | Membintangi atau menghapus bintang laporan. Bintang muncul di katalog dan di **My favorites**. |
| **Schedule** | Membuka formulir jadwal untuk laporan ini (memerlukan izin menjadwalkan). |
| **Open in Explorer** | Membuka explorer yang cocok, misalnya Employee untuk laporan workforce. Tidak semua laporan memilikinya. |
| **Export CSV**, **Export PDF**, **Export Excel** | Mengunduh laporan dengan filter yang ada di halaman. Hanya ditampilkan kepada orang yang boleh mengunduh. |

Kami membuka menunya dan menutupnya. Kami tidak menggunakan pilihan manapun.
