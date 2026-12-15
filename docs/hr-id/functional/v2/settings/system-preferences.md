# **System Preferences**

**System Preferences** menyimpan bawaan untuk seluruh perusahaan: berapa banyak baris yang ditampilkan daftar, bagaimana tanggal dan uang ditulis, bahasa mana yang ditawarkan, dan beberapa sakelar yang memengaruhi setiap karyawan. Ikon roda gigi membuka halaman ini pertama.

**Lokasi:** Settings → General → System Preferences (`/settings/system-preferences-view/`). Ikon roda gigi membuka halaman ini.

**Siapa:** Setiap blok hanya tampil bagi orang dengan izin yang sesuai, sehingga halaman terlihat berbeda bagi orang yang berbeda (lihat tabel di atas). Administrator melihat semuanya. Kartu "About" di bawah tampil bagi setiap pengguna yang masuk.

Halaman dibagi menjadi kartu-kartu. Bagian ini mencakup setiap item. Lima sakelar dan Prefix juga dijelaskan, dengan tangkapan layar, dalam [bab Employee](/hr-id/functional/v2/employee): lihat [Settings that affect employees](/hr-id/functional/v2/employee).

![System Preferences dengan General Defaults dan Formatting and Localization](media/settings-system-preferences.png)

1. Default Expire Days
2. Default Records Per Page
3. Currency Symbol dan Position
4. Date Format
5. Time Format

Setiap baris memiliki tombol **Save** sendiri. Simpan hanya baris yang Anda ubah.

## **General Defaults**

| Pengaturan | Apa fungsinya | Nilai yang diizinkan dan bawaan |
|---|---|---|
| **Default Expire Days** | Berapa hari pengumuman baru tetap aktif ketika penulisnya tidak mengatur tanggal kedaluwarsa. | Bilangan bulat, 0 atau lebih. Perusahaan contoh memiliki 30. Disimpan per perusahaan. |
| **Default Records Per Page** | Berapa banyak baris yang ditampilkan tampilan daftar pada satu halaman. | Bilangan bulat, 1 atau lebih (wajib). Contoh menampilkan 50. Ini preferensi Anda sendiri untuk perusahaan yang dipilih; mengubahnya tidak mengubah daftar orang lain (dibaca dari kode produk). |

## **Formatting and Localization**

| Pengaturan | Apa fungsinya | Nilai yang diizinkan dan bawaan |
|---|---|---|
| **Prefix** | Teks yang diletakkan di depan setiap Badge ID baru (perusahaan contoh menggunakan `LW-`). | Hingga 5 karakter, wajib. Lihat [bab Employee](/hr-id/functional/v2/employee). |
| **Currency Symbol** | Simbol yang ditampilkan di samping jumlah uang, seperti `$` atau simbol euro. Ia bagian dari pengaturan Payroll perusahaan. | Hingga 5 karakter, wajib. |
| **Position** | Apakah simbol diletakkan sebelum jumlah (**Prefix**) atau sesudahnya (**Suffix**). | Prefix atau Suffix. Contoh menggunakan Prefix. |
| **Date Format** | Bagaimana tanggal ditulis di mana-mana dalam MAX HRMS untuk perusahaan yang dipilih. | Sebelas format, dari `30-12-2023` dan `12/30/2023` hingga `Monday, January 1, 2023`. Bidang menampilkan baris tanda strip ketika belum ada yang memilih format, yang memang terjadi di perusahaan contoh. |
| **Time Format** | Bagaimana waktu ditulis. | **12 Hr.** (`06:00 PM`) atau **24 Hr.** (`18:00`). Tanda strip sampai seseorang memilih. |

Date Format dan Time Format hanya tampil bagi orang yang boleh mengubah perusahaan. Keduanya tersimpan dengan tombol **Save** sendiri dan berlaku untuk perusahaan yang dipilih; dengan All Company terpilih, keduanya ditulis ke setiap perusahaan (dibaca dari kode produk).

## **Data and Access Controls**

Lima sakelar dan drop-down, semuanya dijelaskan dalam [bab Employee](/hr-id/functional/v2/employee): **Restrict Login Account**, **Restrict Profile Edit**, **Work Information Tracking** dengan daftar **Tracking Fields**-nya, dan **Default Export Access**. Sakelar tersimpan seketika Anda mengubahnya (dibaca dari kode halaman; kami tidak mengubahnya pada workspace bersama). Tracking Fields memiliki tombol Save sendiri. Di perusahaan contoh keempat sakelar aktif, dan sepuluh bidang informasi kerja dilacak: Department, Job Position, Job Role, Reporting Manager, Shift, Work Type, Employee Type, Work Location, Company, dan Basic Salary.

Dua hal tentang sakelar-sakelar ini yang tidak dikatakan halaman:

- **Restrict Profile Edit menambah aturan ke Menu Access Restrictions.** Ketika aktif, entri **Profile Edit Access** muncul di [Menu Access Restrictions](/hr-id/functional/v2/settings/menu-access), dan orang harus terdaftar di sana (atau memegang izin yang sesuai) untuk mengedit profilnya sendiri. Dibaca dari kode produk: mengaktifkan sakelar membuat aturan kosong, sehingga tidak ada yang dapat mengedit profilnya sendiri sampai Anda mendaftarkan orang di sana, kecuali mereka memegang izin yang sesuai. Anda yang memutuskan siapa yang diizinkan di Menu Access Restrictions.
- **Default Export Access** disimpan per perusahaan. Superuser selalu dapat mengekspor, apa pun isi sakelarnya.

![System Preferences digulir ke bawah ke Data and Access Controls, Languages, dan About](media/settings-system-preferences-more.png)

1. Data & Access Controls
2. Languages
3. About

## **Languages**

**Enabled Languages** menentukan bahasa mana yang ditawarkan language switcher kepada karyawan perusahaan yang dipilih. Daftarnya memiliki tiga belas bahasa (English (US), Deutsch, Espanol, Francais, Arabic, Portuguese (Brazil), Simplified dan Traditional Chinese, Italian, Turkish, Ukrainian, Romanian, dan Russian). Perusahaan contoh hanya memiliki **English (US)** terpilih, dan bilah atasnya tidak memiliki ikon bahasa. **Save Changes** menyimpan pilihan.

Dibaca dari kode produk: ikon bahasa di bilah atas hanya muncul ketika **dua atau lebih** bahasa terpilih. Teks bantuan menyatakan "Leave empty to enable every language", tetapi daftar kosong sebenarnya menyembunyikan switcher, jadi pilih setidaknya dua bahasa jika Anda ingin orang dapat mengganti bahasa.

## **About**

Kartu kecil dengan versi MAX HRMS (di sini **MAX HRMS 2.4.0**) dan tautan **Release notes** ke rilis yang sesuai di GitHub. Sebutkan versi saat Anda melaporkan masalah. Semua orang yang dapat membuka Settings melihatnya.
