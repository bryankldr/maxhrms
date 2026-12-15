# **Konfigurasi Penggajian**

**Penggajian → Konfigurasi** berisi komponen-komponen penyusun gaji. Halaman ini memiliki enam tab, dan halaman akan terbuka pada tab terakhir yang Anda gunakan.

Buka **Penggajian → Konfigurasi**. Halaman ini memiliki enam tab, dan akan terbuka pada tab terakhir yang Anda gunakan.

## **Struktur Gaji**

![Tab Struktur Gaji berisi tiga struktur](media/configuration-salary-structures.png)

1. Tab-nya
2. Cari dan Buat
3. Struktur-strukturnya
4. Karyawan yang menggunakan masing-masing struktur

**Struktur gaji** adalah kumpulan tunjangan dan potongan dengan nama tertentu. Tetapkan struktur ini ke kontrak yang aktif dan karyawan akan menerima seluruh isinya. Daftar menampilkan Title, Allowances, Deductions, dan karyawan pada setiap struktur. Data demo memiliki tiga struktur: US Hourly - Non-Exempt, US Sales - Base plus Commission, dan US Salaried - Exempt.

![Formulir Buat Struktur Gaji dengan mode dan daftar komponen](media/salary-structure-form.png)

1. Title dan Structure Mode
2. Kolom pencarian komponen
3. Daftar komponen
4. Simpan

**Structure Mode** sangat penting:

- **Gross Up**: gaji pokok adalah dasar gaji dan tunjangan ditambahkan ke dalamnya.
- **CTC Down**: gaji adalah nilai bruto (gross) dan komponen-komponennya membagi nilai tersebut.

Centang komponen yang akan disertakan. Tabel menampilkan urutan (sequence), jenis (pendapatan, potongan pra-pajak, atau potongan), perhitungan, dan kapan komponen berlaku. Komponen dihitung dari atas ke bawah, dan suatu komponen hanya dapat menggunakan komponen yang tercantum di atasnya.

![Detail struktur gaji dengan komponen, karyawan, dan contoh perhitungan](media/salary-structure-detail.png)

1. Chip-chip ringkasan
2. Catatan tentang cara membaca gaji pokok
3. Tab untuk komponen, karyawan, dan contoh perhitungan
4. Daftar komponen
5. Duplikat, Edit, dan Hapus

Klik sebuah struktur untuk melihat detailnya. Contoh yang ditampilkan adalah US Salaried - Exempt, struktur Gross Up dengan 3 pendapatan, 4 potongan, dan 22 karyawan. Setiap komponen menunjukkan apakah komponen tersebut di-prorate, dihitung dalam CTC, dikenakan pajak, batas maksimumnya (ceiling), dan kapan berlaku. Catatan di bawah chip menjelaskan dari mana gaji pokok berasal untuk struktur ini. Tab **Employees** mencantumkan karyawan yang menggunakan struktur tersebut, dan **Example calculation** menghitung contoh gaji. **Duplicate** menyalin struktur.

## **Tunjangan (Allowances)**

![Tab Tunjangan dengan tabel pendapatan](media/configuration-allowances.png)

1. Tab-nya
2. Cari, lihat, filter, aksi, dan Buat
3. Chip untuk Taxable, Non Taxable, Fixed, dan Not Fixed
4. Daftar tunjangan

Kolomnya adalah Allowance, Code, Taxable, Calculation, dan Applied To. Data demo memiliki lima tunjangan: Annual Performance Bonus (25% dari gaji pokok), Overtime Pay, Sales Commission (10% dari gaji pokok, khusus departemen Sales), Home Office Stipend, dan Commuter Benefit (tidak dikenakan pajak). Klik **Actions → Add from library** untuk memuat komponen yang sudah tersedia.

![Pustaka komponen dengan pendapatan India dan potongan PF](media/component-library.png)

1. Daftar komponen yang sudah tersedia
2. Pengingat bahwa tarif dapat berubah
3. Add selected

Setiap item di pustaka dibuat sebagai tunjangan atau potongan biasa yang dapat Anda edit. Item yang sudah Anda miliki ditandai *Already added* dan tidak ada yang ditimpa.

Klik **Create** untuk membuat tunjangan baru. Formulirnya memiliki tiga langkah.

![Formulir Tunjangan langkah 1 Basics](media/allowance-form-basics.png)

1. Langkah-langkahnya
2. Title dan Sequence
3. Code dan One Time Date
4. Saklar Taxable dan This Is Basic Pay
5. Tombol-tombolnya

**Basics:** judul, **Sequence** (urutan perhitungan), kode, tanggal satu kali (opsional), apakah dikenakan **Taxable**, dan apakah merupakan **gaji pokok**.

![Formulir Tunjangan langkah 2 Amount](media/allowance-form-amount.png)

1. Saklar Fixed
2. Amount
3. Penjelasan cara perhitungannya
4. Tombol-tombolnya

**Amount:** baik berupa nominal **tetap** (fixed) maupun tarif **berdasarkan** hal lain. Pilihannya adalah Basic Pay, Percentage of Another Component, Custom Formula, Balance of CTC, Children, Regular Overtime, Week Off Overtime, Holiday Overtime, Shift, Work Type, dan Attendance. Sebuah kotak menjelaskan hasilnya dengan bahasa sederhana. Anda juga dapat menetapkan batas maksimum.

![Formulir Tunjangan langkah 3 Applies to](media/allowance-form-applies-to.png)

1. Siapa yang menerimanya
2. Tabel karyawan
3. Kondisi-kondisinya
4. Tombol-tombolnya

**Applies to:** siapa yang menerimanya. Karyawan pada struktur yang memuat komponen tersebut akan menerimanya secara otomatis. Centang orang lain untuk memberikannya di luar struktur, atau pilih **All Employees**, departemen, jabatan (job position), atau peran kerja (job role). Di bagian **When it applies** Anda dapat menambahkan aturan seperti "Basic pay is greater than ..." dan menambahkan lebih dari satu aturan. Aturan yang tidak terpenuhi akan meninggalkan baris bernilai nol pada slip gaji, bukan menghilangkannya.

## **Potongan (Deductions)**

![Tab Potongan](media/configuration-deductions.png)

1. Tab-nya
2. Toolbar
3. Chip untuk Pretax, Fixed, dan Not Fixed
4. Daftar potongan

Potongan menggunakan formulir tiga langkah yang sama dan aturan yang sama. Data demo memiliki enam potongan: Health Insurance Premium dan 401(k) Contribution (pra-pajak) serta empat pajak (Social Security, Medicare, pajak penghasilan Illinois, dan pajak penghasilan negara bagian kedua yang berlaku untuk 10 karyawan). Potongan memiliki beberapa hal tambahan:

- Potongan **Pretax** dikurangkan sebelum pajak dihitung.
- Potongan dapat didasarkan pada **Basic Pay**, **Gross Pay**, **Taxable Gross Pay**, **Net Pay**, komponen lain, atau rumus kustom.
- **Kontribusi pemberi kerja (employer contribution)** adalah angka pelaporan. Ia tidak pernah mengurangi gaji karyawan.

Potongan dihitung berdasarkan urutan **Sequence**. Jika satu potongan membaca nilai potongan lain, berikan nomor urutan yang lebih kecil pada potongan yang dibaca.

## **Default Sistem**

![Tab System Defaults berisi item pembayaran bawaan](media/configuration-always-applied.png)

1. Tab-nya
2. Pendahuluan
3. Sebelas item bawaan
4. Kolom Pajak

Sebelas item pembayaran ada di setiap perusahaan dan tidak dapat ditambahkan atau dihapus: **Loan**, **Salary advance**, **Reimbursement**, **Arrears**, **Leave encashment**, dan **Bonus point encashment** (pendapatan), serta **Loan repayment**, **Salary advance repayment**, **Fine**, **Attendance penalty**, dan **Recovery** (potongan pra-pajak). Yang dapat Anda ubah adalah cara setiap item dikenakan pajak. Halaman ini menampilkan jenis tiap item, perlakuan pajaknya, dan deskripsi satu baris.

## **Arrears & Recovery**

![Tab Arrears dan Recovery dengan entri draf dan yang sudah dikonfirmasi](media/configuration-arrears-recovery.png)

1. Tab-nya
2. Toolbar
3. Entri-entri
4. Kolom Applied In

Gunakan bagian ini untuk pembayaran tertunggak (**Arrears**) atau uang yang harus ditarik kembali (**Recovery**) yang bukan bagian dari pinjaman. Sebuah entri masuk ke slip gaji hanya setelah **dikonfirmasi (Confirmed)**. Kolomnya adalah Employee, Type, Title, Amount, Pay Date, Status, dan Applied In (*Applied*, *Pending*, atau *Not Applied*). Di data demo terdapat 8 entri: enam yang sudah Confirmed dan Applied, sebagian besar arrears komisi penjualan, dan dua yang berstatus Draft (satu award arrears dan satu recovery untuk cuti yang dibayar berlebih) yang menunjukkan *Not Applied*.

![Formulir Arrears & Recovery](media/arrears-recovery-form.png)

1. Employee dan Type
2. Title dan Pay Date
3. Amount dan Taxable
4. Status
5. Reason
6. Simpan

Atur **Taxable** ke Yes atau No, atau biarkan mengikuti perlakuan standar untuk item tersebut. Entri baru dimulai sebagai Draft.

![Menu Actions pada Arrears & Recovery dengan Import dan Delete](media/arrears-recovery-actions-menu.png)

1. Tombol Actions
2. Menunya

*Menu ini berisi Import dan Delete.*

**Import** menerima file Excel. Unduh templatnya dan isi Badge ID, Type (Arrears atau Recovery), Title, Amount di atas nol, Pay Date (YYYY-MM-DD), Taxable / Pre-Tax (Yes, No, atau kosong), dan Reason (opsional). File akan dipratinjau dan diperiksa sebelum apa pun disimpan, dan setiap baris yang diimpor dimulai sebagai Draft.

## **Periode gaji dan slip gaji otomatis**

![Tab Payslip Auto Generation dengan satu perusahaan](media/payslip-auto-generation.png)

1. Tab-nya
2. Cari dan Buat
3. Periode gaji perusahaan
4. Aksi pada baris

Setiap perusahaan memiliki satu pengaturan periode gaji. Di data demo, Lakeside Works Inc. menggunakan bulan kalender (dimulai tanggal 1), dibayarkan pada hari terakhir periode, dan pembangkitan otomatis dimatikan. Ikon pada sebuah baris menjalankan periode sekarang, mengeditnya, atau menghapusnya.

![Formulir periode gaji](media/pay-period-form.png)

1. Periode ini dan tanggal gajinya
2. Period Runs
3. Pay Day
4. Generate Payslips Automatically
5. Company
6. Simpan

- **Period Runs** bisa berupa *bulan kalender* (dimulai tanggal 1) atau siklus yang dimulai pada hari yang Anda pilih.
- **Pay Day** adalah hari terakhir periode atau hari tetap.
- **Generate Payslips Automatically**, jika aktif, membuat slip gaji berstatus Draft untuk karyawan perusahaan pada hari setelah setiap periode berakhir. Sebuah periode diklaim sebelum dibangkitkan, sehingga dua proses tidak pernah menghasilkan periode yang sama. Memerlukan proses penjadwal (scheduler) MAX HRMS untuk berjalan.
