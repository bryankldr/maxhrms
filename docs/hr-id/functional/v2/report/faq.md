# **Pertanyaan yang Sering Diajukan**

Jawaban singkat untuk pertanyaan yang sering muncul tentang Laporan.

## **Saya mengklik laporan dan mendapat jendela Print, bukan laporannya. Di mana laporannya?**
Itulah cara kerja 2.4.0. Katalog membuka jendela Print agar Anda dapat pratinjau dan mengunduh. Halaman lengkap, dengan filter, perbandingan, dan drill-down, memiliki alamat yang Anda ketik: `/report/standard/<address ending>/`, misalnya `/report/standard/turnover-attrition/`. Lihat [Buka laporan di halamannya sendiri](/hr-id/functional/v2/report/open-a-report).

## **Mengapa saya tidak dapat melihat menu Laporan?**
Menu memerlukan setidaknya salah satu izin *view* yang tercantum di [Di mana Laporan berada dan siapa yang melihatnya](/hr-id/functional/v2/report#where-reports-is-and-who-sees-it). Tanyakan kepada administrator Anda.

## **Mengapa katalog menampilkan kurang dari 34 laporan?**
Setiap laporan memiliki izinnya sendiri, dan laporan yang tidak boleh Anda lihat dihilangkan. Grup yang kosong disembunyikan. Misalnya seseorang dengan hanya *view attendance* melihat empat laporan.

## **Mengapa saya tidak dapat melihat tab Audit?**
Ia memerlukan *view employee* (atau superuser).

## **Tombol Unduh berwarna abu-abu. Mengapa?**
Tiga alasan: pratinjau belum selesai memuat (tunggu sebentar atau klik **Generate / Refresh Preview**), Anda memilih **Custom range** dan tanggal hilang atau akhir sebelum awal, atau Anda boleh melihat laporan tetapi tidak memiliki akses ekspor. Dalam kasus terakhir jendela menyatakannya.

## **Berapa banyak baris yang dimiliki unduhan?**
Excel dan CSV berhenti pada 5.000 baris. PDF berhenti pada 500. Gunakan Excel untuk ekstrak yang lebih besar.

## **Apa bedanya jendela cetak dan halaman laporan?**
Jendela cetak hanya memiliki periode dan memberi Anda file. Ia menghitung semua karyawan, aktif dan nonaktif. Halaman laporan memiliki filter, perbandingan, grafik, dan drill-down dan dimulai hanya dengan karyawan aktif.

## **Apa arti waktu di samping laporan?**
Kapan **Anda** terakhir membukanya. Ini tidak dibagikan. Tanda pisah berarti Anda belum membukanya.

## **Mengapa laporan Turnover mengabaikan periode yang saya pilih?**
Ia selalu menggunakan enam bulan bergulir tetap, sehingga tarifnya dapat dibandingkan dari satu run ke run berikutnya. Judulnya menyatakannya.

## **Mengapa laporan kosong?**
Periode default adalah **Bulan ini**, dan pada bulan yang sepi mungkin tidak ada data. Pilih **90 hari terakhir**, **Tahun lalu**, atau **Sepanjang waktu**. Data rekrutmen sering lebih tua dari satu bulan.

## **Mengapa angka pada Absenteeism Rate dan Unscheduled Absence tidak cocok dengan jadwal saya?**
Dalam 2.4.0 kedua laporan ini menggunakan satu kalender perusahaan (Senin hingga Jumat, hari libur, dan cuti perusahaan dikeluarkan). Sumber 2 Desember 2026 mengubahnya agar mengikuti jadwal masing-masing orang. Lihat catatan di bawah [Apa yang baru dalam 2.4.0](/hr-id/functional/v2/report#what-is-new-in-2-4-0).

## **Saya mencoba "Export selected" dan tidak ada yang dikirim lewat e-mail. Mengapa?**
MAX HRMS langsung menampilkan *queued* tanpa memeriksa jawaban. File hanya tiba jika akun Anda memiliki alamat e-mail, e-mail keluar perusahaan diatur, dan kurang dari empat ekspor yang berjalan. Periksa alamat e-mail akun Anda terlebih dahulu.

## **Jadwal saya tidak pernah tiba. Mengapa?**
Periksa ini, berurutan: jadwal berstatus **Aktif** di tab Jadwal; setidaknya satu penerima memiliki alamat e-mail; e-mail keluar perusahaan terkonfigurasi; tugas latar belakang per jam (`manage.py run_scheduler`) berjalan; dan pemilik jadwal masih memiliki akses lihat dan ekspor. **Send now** dari jendela detail jadwal adalah uji cepat.

## **Bagaimana cara menghapus tampilan tersimpan?**
Klik **×** di samping namanya di kolom kiri dan konfirmasi. Laporan di dalamnya tidak terpengaruh.

## **Apakah ada batasan favorit?**
Ya, 10 laporan.

## **Bisakah saya menyimpan laporan dengan filternya?**
Tampilan tersimpan hanya mengelompokkan laporan. Untuk menyimpan filter, buka halaman laporan, atur filternya, dan gunakan **Filter → Saved filters → Save as…**. Ini disimpan untuk Anda, untuk laporan tersebut.

## **Di Explorer, mengapa label Rows dan Columns tampak terbalik?**
Keduanya tertukar dalam 2.4.0: field di kotak **Rows** di atas menjadi kolom melintasi tabel, dan field di daftar **Columns** di kiri menjadi baris. Abaikan labelnya dan perhatikan tabelnya.

## **Explorer menampilkan peringatan tentang 5.000 baris. Sekarang bagaimana?**
Ia hanya memuat 5.000 baris pertama. Gunakan **Filter** untuk mempersempit data atau gunakan laporan standar untuk subjek tersebut.

## **Ke mana pilihan "Table Barchart" pergi?**
Daftar View As 2.4.0 memiliki dua belas pilihan dan tidak ada Table Barchart. Panduan lama yang mencantumkannya ditulis untuk versi sebelumnya.

## **Mengapa jumlah payroll tidak memiliki tanda mata uang?**
Dalam 2.4.0 halaman laporan menampilkan jumlah sebagai angka biasa. File yang Anda unduh adalah pilihan yang lebih baik untuk menyajikannya.
