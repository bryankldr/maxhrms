# **Contributions (Kontribusi)**

Halaman **Contributions** menjumlahkan besaran yang dipotong dari karyawan dan yang menjadi kewajiban pemberi kerja, untuk rentang tanggal mana pun.

Halaman **Contributions** menjumlahkan besaran yang dipotong dari karyawan dan yang menjadi kewajiban pemberi kerja, untuk rentang tanggal mana pun. Halaman ini tidak ada di sidebar pada versi 2.4.0, tetapi tersedia di `/payroll/contributions/` dan angka-angkanya juga digunakan oleh dashboard.

![Halaman Contributions dengan filter, total, dan tabel komponen](media/contributions-page.png)

1. Export
2. Filter From, To, dan status
3. Total untuk yang dipotong dari karyawan, porsi pemberi kerja, dan jumlah yang harus disetor
4. Tabel per komponen

Suatu komponen muncul di sini ketika kontribusi pemberi kerjanya berupa persentase di atas nol atau rumus. Angka-angkanya dibaca dari slip gaji sebagaimana telah diterbitkan, bukan dihitung ulang. Halaman terbuka pada bulan berjalan yang belum memiliki slip gaji, jadi atur tanggalnya terlebih dahulu. Pada tangkapan layar, tanggal diatur dari 1 Januari sampai 31 Desember 2026 dan status diset ke Paid: halaman menghitung 111 slip gaji untuk 37 karyawan dan mencantumkan tiga komponen, Social Security (6.2%), 401(k) Contribution (4.0% employer), dan Medicare (1.45%). Withheld from employees adalah $133,821.01, employer share $114,566.64, dan amount to remit $248,387.65. Mengubah tanggal tidak mengubah jumlahnya (1 Agustus sampai 31 Oktober menghasilkan 111 yang sama). Tampilan This Year pada dashboard menunjukkan 102 slip gaji berbayar karena batch menampilkan 34 karyawan aktif masing-masing, sementara daftar slip gaji mereka berisi 37 (angka di samping *Select*): Contributions menghitung setiap slip gaji berbayar, sehingga tiga slip gaji tambahan per batch (9 secara keseluruhan) tampak seperti milik karyawan yang tidak ada dalam daftar aktif.
