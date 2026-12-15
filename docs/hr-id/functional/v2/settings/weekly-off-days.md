# **Weekly Off Days**

Halaman ini termasuk grup **Organization** pada Settings, yang menjelaskan perusahaan: perusahaan apa saja yang ada, bagaimana perusahaan dibagi menjadi departemen, posisi pekerjaan dan peran apa saja yang termasuk di dalamnya, serta hari apa saja yang menjadi hari libur mingguan. Setiap halaman memerlukan izin *view* untuk itemnya masing-masing. Ravi, Sofia, dan Tom tidak dapat membuka satupun.

::: warning Hati-hati
Hari libur mingguan dibaca oleh kehadiran, cuti, dan roster shift, sehingga kesalahan di sini muncul di beberapa modul.
:::

**Lokasi:** Settings → Organization → Weekly Off Days (`/settings/company-leaves-view/`).

**Siapa:** Orang dengan izin *view company leaves*.

Halaman ini mendefinisikan hari-hari yang libur setiap minggu untuk seluruh perusahaan, seperti Sabtu dan Minggu. Dibaca dari kode produk: kehadiran (hari kerja dan ringkasan bulanan), pengajuan cuti (hari tidak dihitung sebagai cuti), dan roster shift semuanya membaca daftar ini, sehingga kesalahan di sini muncul di beberapa modul.

::: info Setelah 2.4.0: posisinya dalam urutan roster
(dibaca dari sumber 2 Desember 2026). Roster kini menentukan hari kerja setiap orang. Entri roster yang diterbitkan secara manual menang lebih dulu, lalu hari libur, lalu **daftar ini**, lalu entri yang ditulis oleh permohonan shift dan rotasi, dan terakhir jadwal shift orang itu sendiri. Jadi hari libur mingguan berlaku kecuali perencana mengatur orang dan hari itu secara manual, atau jatuh pada hari libur. Shift tanpa jadwal pada hari kerja juga diperlakukan sebagai libur minggu bagi orang di dalamnya, bahkan ketika hari itu tidak ada dalam daftar ini. Lihat [bab Employee](/hr-id/functional/v2/employee), bagian *After 2.4.0: the roster decides who works when*.
:::

![Daftar Weekly Off Days](media/settings-weekly-off-days.png)

1. Kotak pencarian
2. Filter
3. Create
4. Tabel
5. Ikon Edit dan Delete

Tabel memiliki **Based On Week**, **Based On Week Day**, **Company**, dan **Actions**. Perusahaan contoh memiliki dua baris: **All** weeks, **Sunday** dan **All** weeks, **Saturday**. Klik baris untuk membuka detailnya dengan **Edit** dan **Delete** serta panah untuk berpindah ke record berikutnya. **Filter** menawarkan satu filter, *Weekly Off Day*.

Klik **Create** untuk menambah aturan.

![Jendela Create Weekly Off Days](media/settings-weekly-off-days-form.png)

1. Based On Week
2. Based On Week Day
3. Tombol-tombol Save

- **Based On Week** menyatakan pada minggu-minggu mana hari itu libur: **All** (bawaan), atau hanya minggu **First, Second, Third, Fourth**, atau **Fifth Week** dalam sebulan.
- **Based On Week Day** wajib: Senin sampai Minggu.

Misalnya, "Second Week, Saturday" membuat hanya Sabtu kedua setiap bulan menjadi hari libur, dan "All, Sunday" membuat setiap Minggu menjadi hari libur. Pasangan minggu dan hari yang sama tidak dapat ditambahkan dua kali (dibaca dari kode produk). Formulir tidak menanyakan perusahaan; daftar menunjukkan perusahaan mana yang memiliki setiap aturan.
