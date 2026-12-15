# **Cetak dan Unduh**

Mengklik laporan di katalog membuka jendela **Print**. Halaman ini menjelaskan cara menggunakannya dan apa yang dikandung unduhan.

Klik laporan mana pun di katalog dan jendela **Print** terbuka. Ini adalah cara tercepat mendapatkan laporan sebagai file. Ia memiliki periode, pratinjau PDF langsung, dan dua tombol unduh.

![Jendela cetak untuk Workforce Composition dengan pratinjau PDF](media/report-print-window.png)

1. Kotak periode
2. Pratinjaunya
3. Generate / Refresh Preview
4. Download Excel
5. Download PDF

*Periode diubah menjadi Last 90 days.*

## **Menggunakan jendela cetak**

1. Buka **Laporan → Standard Reports** dan klik laporan. Jendela berjudul **Print** dan nama laporannya terbuka. Pratinjau dibuat segera setelah jendela terbuka, untuk **Bulan ini**.
2. Buka **Select period** dan pilih periode lain jika Anda memerlukan. Pratinjau menyegarkan sendiri sesaat setelah setiap perubahan. Pilihannya sama seperti di halaman laporan: **Custom range**, **This month**, **Last month**, **Last 30 days**, **Last 90 days**, **Last year** (seluruh tahun kalender sebelumnya), dan **All time**.
3. Baca pratinjaunya. Ia menampilkan letterhead perusahaan, siapa yang membuat file dan kapan, id laporan dan jumlah baris, sorotan satu baris, filter yang diterapkan, metrik utama, dan tabel detail.
4. Klik **Download Excel** atau **Download PDF**. Tombol berwarna abu-abu selama pratinjau dimuat dan kapan pun pengaturan tidak lagi cocok dengan pratinjau. **Generate / Refresh Preview** memuatnya lagi secara manual.

**Jendela ini hanya memiliki satu pengaturan: periode.** Orang yang dihitung adalah *semua* karyawan, aktif dan nonaktif, yang dapat berbeda dari halaman laporan, di mana **Employment status** dimulai pada Active. Jika Anda memerlukan filter seperti satu departemen, buka laporan di halamannya sendiri (lihat [Buka laporan di halamannya sendiri](/hr-id/functional/v2/report/open-a-report)).

## **Custom range**

Pilih **Custom range** dan dua kotak tanggal muncul. Keduanya harus diisi, dan tanggal akhir tidak boleh sebelum tanggal awal. Sampai saat itu MAX HRMS menampilkan pesan merah dan menjaga tombol unduh berwarna abu-abu.

![Jendela cetak dengan Custom range dipilih dan pesan tentang tanggal yang hilang](media/report-print-custom-dates.png)

1. Kotak periode
2. Tanggal awal
3. Tanggal akhir
4. Pesan merah tentang tanggal yang hilang

## **Apa yang Anda dapatkan**

- **Excel** memberikan hingga 5.000 baris. **CSV** juga hingga 5.000 baris dan tersedia dari halaman laporan (lihat [Menu Actions](/hr-id/functional/v2/report/open-a-report#the-actions-menu)).
- **PDF** menampilkan 500 baris pertama. Jendela mengingatkan Anda: *PDF shows the first 500 rows. Use Excel for a fuller extract.*
- Setiap file membawa letterhead perusahaan, filter yang diterapkan, metrik utama, dan tabel.
- Pratinjau tidak dihitung sebagai unduhan. Unduhan nyata dihitung, dan muncul di [tab Audit](/hr-id/functional/v2/report/audit-and-schedule) dengan formatnya.
- Jika Anda boleh melihat laporan tetapi tidak mengunduhnya, jendela hanya menampilkan *You can view this report but do not have export permission.*

Kami membuka jendela, mengubah periode, dan membaca pratinjau. Kami **tidak** mengklik **Download Excel** atau **Download PDF** (workspace demo bersifat bersama dan unduhan ditulis ke log audit), sehingga isi file yang diunduh di luar pratinjau berasal dari kode produk.
