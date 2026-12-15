# **Explorer**

Explorer membangun tabel pivot dan grafik dari data suatu modul. Ini adalah alat untuk memotong data dengan cara Anda sendiri ketika tidak ada laporan standar yang menjawab pertanyaan.

**Explorer** adalah alat pivot: Anda memilih baris dan kolomnya dan MAX HRMS menghitung datanya. Gunakan laporan standar ketika ada yang sudah menjawab pertanyaan Anda. Gunakan Explorer untuk memotong data modul dengan cara Anda sendiri. Buka dari **Laporan → Explorer**, atau dari **Open in Explorer** pada halaman laporan.

## **Pilih modul**

![Halaman Explorer dengan satu kartu untuk setiap modul](media/report-explorer-picker.png)

1. Catatan di bagian atas
2. Tombol Standard Reports
3. Kartu modul

Ada satu kartu untuk setiap modul yang dapat Anda buka: **Employee**, **Attendance**, **Leave**, **Payroll**, **Recruitment**, **Asset**, dan **Performance**. Kartu memerlukan izin *view* yang sesuai (misalnya *view payslip* untuk Payroll). Modul yang tidak terinstal tidak memiliki kartu. Administrator di workspace demo melihat ketujuhnya. Klik **Open explorer** pada kartu. **Standard Reports** membawa Anda kembali ke katalog.

## **Explorer suatu modul**

![Explorer Employee dengan tombolnya, kotak perhitungan, kotak field, dan tabel](media/report-explorer-employee.png)

1. Filter
2. Templates
3. Export Table
4. View As
5. Kotak perhitungan
6. Kotak Rows
7. Daftar Columns
8. Tabel

Halaman memiliki bagian-bagian berikut:

- **Filter**, **Templates**, dan **Export Table** di kanan atas.
- **View As** memilih cara menampilkan hasil.
- **Kotak perhitungan** (dimulai dengan **Count**) memilih apa yang dihitung.
- Kotak **Rows** di atas dan daftar **Columns** di sebelah kiri berisi field yang dapat Anda seret.
- Strip sempit bernama **Available fields** di paling kiri berisi field yang tidak dipakai. Klik panahnya untuk membukanya.
- **Tabel** atau grafik berada di bawah.

Saat Anda membuka explorer untuk pertama kali, ia menampilkan tabel biasa dengan satu baris untuk setiap catatan dan satu kolom untuk setiap field dalam daftar Columns. Untuk Employee, itu adalah Badge ID, Name, Phone, Email, Department, Job Position, Job Role, Shift, dan Company. Field lainnya, seperti Gender, Work Type, dan Employee Type, menunggu di **Available fields**.

## **Membangun pivot**

Seret field lewat gagangnya dan letakkan di kotak lain. Halaman menyatakan: *Drag fields between the boxes below to change how this report is grouped.*

::: warning Hati-hati
Kedua label tertukar dalam 2.4.0. Field yang Anda letakkan di kotak berlabel **Rows** (di atas) diuraikan **melintasi** tabel sebagai judul kolom. Field dalam daftar berlabel **Columns** (di kiri) berjalan **ke bawah** tabel sebagai baris. Kami memeriksanya di workspace demo: Gender di kotak atas membuat kolom Female dan Male, dan Department di daftar kiri membuat satu baris tabel untuk setiap departemen.
:::

Cara tercepat melihat pivot adalah memulai dari template (di bawah). Untuk membangun milik Anda sendiri:

1. Seret **Department** dari daftar Columns ke dalam kotak **Rows**. Department kini berjalan melintasi tabel sebagai judul.
2. Seret field yang tidak Anda perlukan dari daftar Columns ke **Available fields**.
3. Pilih perhitungan di kotak perhitungan. **Count** adalah default. Lainnya termasuk **Count Unique Values**, **List Unique Values**, **Sum**, **Integer Sum**, **Average**, dan **Median**, plus beberapa pilihan statistik seperti minimum dan maksimum. Sum dan Average memerlukan field angka.
4. Pilih **View As** untuk melihat angka yang sama sebagai grafik.

Di workspace demo kami menyeret satu field untuk memeriksa arah lalu memuat ulang halaman. Kami tidak menyimpan apa pun.

## **Template**

**Template** mengingat susunan field sehingga Anda tidak perlu membangunnya lagi.

![Menu Templates dengan kotak nama, Save Current Arrangement, dan daftar template](media/report-explorer-templates.png)

1. Kotak nama template
2. Save Current Arrangement
3. Daftar template

Explorer Employee dilengkapi enam template siap pakai: **Company Overview**, **Headcount by Job Position**, **Diversity Snapshot**, **Workforce Composition**, **Headcount by state**, dan **Headcount by department and gender**. Klik salah satu untuk menerapkannya. Explorer lain memiliki setnya sendiri. Bin kecil di samping setiap template menghapusnya; MAX HRMS tidak mengizinkan Anda menghapus atau menimpa yang siap pakai (dibaca dari kode produk; kami tidak menjalankannya).

![Explorer Employee setelah menerapkan template Headcount by department and gender](media/report-explorer-pivot.png)

1. Tombol Templates dengan nama template
2. Kotak Rows
3. Daftar Columns
4. Tabel

*Template-nya adalah Headcount by department and gender.*

Tabel menampilkan headcount setiap departemen, dibagi menjadi Female dan Male: Design 5 (3 dan 2), Engineering 14 (8 dan 6), Finance 3 (1 dan 2), People 5 (3 dan 2), dan Sales 8 (4 dan 4). Baris total membaca 19 Female, 16 Male, dan 35 keseluruhan. Untuk menghapus template, klik lagi di daftar: halaman dimuat ulang ke tabel biasa.

Untuk menyimpan susunan Anda sendiri, ketik nama di kotak dan klik **Save Current Arrangement**. Ini disimpan hanya untuk Anda dan hanya untuk explorer tersebut. Nama yang sudah dipakai oleh template Anda sendiri akan ditimpa (dibaca dari kode produk). Kami tidak menyimpan template di workspace demo.

## **Lihat sebagai grafik**

**View As** memiliki dua belas pilihan: **Table**, **Heatmap**, **Row Heatmap**, **Col Heatmap**, **Horizontal Bar Chart**, **Horizontal Stacked Bar Chart**, **Bar Chart**, **Stacked Bar Chart**, **Line Chart**, **Area Chart**, **Scatter Chart**, dan **Multiple Pie Chart**. Heatmap mewarnai sel tabel berdasarkan ukuran. Yang lain menggambar grafik dari baris dan kolom yang sama.

![Pivot yang sama ditampilkan sebagai stacked bar chart](media/report-explorer-chart.png)

1. View As
2. Grafiknya

*Grafiknya berbunyi Count vs Gender by Department, dengan satu batang untuk Female dan satu untuk Male serta satu warna untuk setiap departemen.*

## **Memfilter data**

**Filter** membatasi data sebelum dihitung. Setiap baris memiliki tiga bagian: **field**, **operator**, dan **nilai**. Klik **Add more filter** untuk menambah baris dan **Apply** untuk menggunakannya. Filter yang diterapkan tercantum sebagai chip dengan tombol **Clear All**.

![Panel Filter Explorer dengan satu baris kosong, Add more filter, dan Apply](media/report-explorer-filter.png)

1. Tombol Filter
2. Baris filter
3. Add more filter
4. Apply

Field tanggal juga memiliki pilihan relatif seperti today, yesterday, this week, last week, this month, last month, this year, dan last year. Minggu dimulai pada hari pertama minggu yang diatur untuk perusahaan Anda (dibaca dari kode produk; kami tidak menjalankannya).

## **Export Table**

**Export Table** mengunduh apa yang ada di layar, dalam susunan yang Anda bangun. Ia memiliki tiga pilihan.

![Menu Export Table dengan As PDF, As Excel, dan As CSV](media/report-explorer-export-menu.png)

1. Export Table
2. Menunya

Pilihan-pilihannya adalah **As PDF**, **As Excel**, dan **As CSV**. Tombol hanya muncul jika Anda boleh mengekspor data modul (lihat [Di mana Reports berada dan siapa yang melihatnya](/hr-id/functional/v2/report#where-reports-is-and-who-sees-it)). Kami membuka menunya dan menutupnya tanpa memilih format.

## **Batasan**

- Explorer memuat maksimal **5.000 baris** ke browser Anda. Jika modulnya lebih banyak, ia menampilkan peringatan dan bekerja pada 5.000 pertama. Persempit data dengan **Filter**, atau gunakan laporan standar, yang menghitung semuanya di server.
- Pivot dihitung di browser Anda, sehingga hilang ketika Anda meninggalkan halaman kecuali Anda menyimpan template.
- Nama field dan kolom adalah milik modul, misalnya Department atau Job Position. Anda tidak dapat menambah field rumus sendiri.
