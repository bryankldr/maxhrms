# **Pajak Penghasilan (Income Tax)**

**Income Tax** menyimpan filing status: aturan-aturan pajak bernama yang diterapkan penggajian pada setiap kontrak. Buka melalui **Penggajian → Income Tax**.

Buka **Penggajian → Income Tax**. **Filing status** adalah aturan pajak bernama. Tetapkan salah satu ke kontrak dan MAX HRMS akan menghitung pajak penghasilan orang tersebut pada setiap slip gaji.

![Daftar filing status dengan angka ringkasan dan tabel aturan](media/income-tax-list.png)

1. Cari, Actions, dan Create
2. Pita ringkasan
3. Daftar filing status
4. Ikon pada baris

Pita ringkasan menampilkan jumlah filing status yang ada, berapa banyak kontrak yang tercakup, berapa banyak kontrak yang **tidak memiliki filing status** (dan karena itu tidak membayar pajak penghasilan), serta berapa banyak status yang *belum dikonfigurasi* (tanpa slab dan tanpa rumus). Jika ada kontrak tanpa filing status, pemberitahuan merah di bagian atas akan menyatakannya.

Tabel menampilkan nama setiap aturan, cara pajak dihitung (jumlah slab, standard deduction, rebate, atau cess), apa yang menjadi dasarnya (biasanya **Taxable Gross Pay**), tarif tertingginya, dan berapa banyak kontrak yang menggunakannya. Data demo memiliki empat aturan: Head of Household, Married Filing Jointly, Married Filing Separately, dan Single. Bersama-sama mereka mencakup seluruh 35 kontrak (2, 11, 0, dan 22).

![Filing status yang diperluas menampilkan slab dan langkah-langkahnya berurutan](media/income-tax-expanded.png)

1. Tautan perluas
2. Slab dan penyesuaiannya
3. Langkah-langkahnya dalam bahasa sederhana

Klik **How this works the tax out** di bawah sebuah baris untuk melihat slab-nya dan setiap langkah berurutan. Misalnya, aturan Single pada tangkapan layar mengambil Taxable Gross Pay karyawan untuk periode tersebut yang diskalakan ke satu tahun, mengurangi standard deduction sebesar 15,000, menerapkan tujuh slab (10% untuk 12,000 pertama hingga 37% di atas 626,000), mengenakan tarif setiap band hanya pada bagian penghasilan di dalamnya, lalu menskalakan kembali angka tahunan ke periode gaji. Aturan yang juga memiliki rebate atau cess, seperti rezim India, mencantumkan langkah-langkah tersebut juga.

## **Memuat aturan suatu negara**

![Menu Actions Income Tax dengan opsi Load a country's rules](media/income-tax-actions-menu.png)

1. Actions
2. Opsi Load a country's rules

![Pemilih tax pack dengan aturan India dan Amerika Serikat](media/tax-pack-picker.png)

1. Aturan yang sudah tersedia
2. Pengingat untuk memeriksa tarif
3. Load selected

Pemilih ini menawarkan aturan siap pakai untuk India (rezim baru dan lama, FY 2025-26), Amerika Serikat (single dan married filing jointly, 2025), dan Inggris Raya (PAYE untuk England dan Northern Ireland, 2025-26). Centang yang Anda inginkan dan klik **Load selected**. Apa pun yang sudah dimuat ditandai *Already loaded* dan dibiarkan apa adanya. Tarif dan batas pajak berubah setiap tahun, jadi periksa masing-masing terhadap peraturan yang berlaku sebelum membayar siapa pun.

Anda juga dapat klik **Create** untuk menulis filing status sendiri dengan slab. Rumus yang ditulis dalam Python dinonaktifkan kecuali server dijalankan dengan `HORILLA_ALLOW_PYTHON_TAX_FORMULAS=True`. Rumus yang sudah tersimpan tetap berjalan.

Pajak penghasilan bekerja berdampingan dengan, dan ditambahkan ke, setiap potongan yang Anda tandai sebagai statutory deduction di Konfigurasi. Tidak ada yang menggabungkan keduanya menjadi satu angka pajak.
