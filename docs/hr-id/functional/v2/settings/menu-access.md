# **Menu Access Restrictions**

**Menu Access Restrictions** menentukan karyawan biasa mana yang boleh menggunakan daftar singkat fitur terkait karyawan, seperti daftar karyawan dan beberapa grafik dashboard.

**Lokasi:** Settings → General → Menu Access Restrictions (`/settings/user-accessibility/`).

**Siapa:** Entri menu tampil bagi orang dengan izin *view permission*. Mengubah aturan memerlukan *change permission* (dibaca dari kode produk). Administrator dapat membukanya; Ravi, Sofia, dan Tom diarahkan kembali ke dashboard mereka.

Menu menyebut halaman ini **Menu Access Restrictions**, tetapi judul pada halaman adalah **Default Accessibility** (arahkan mouse ke ⓘ kecil untuk "Limit default view access to horilla feature"). Ia tidak menyembunyikan item menu biasa. Ia menentukan karyawan biasa mana yang boleh menggunakan daftar singkat fitur terkait karyawan.

![Daftar Default Accessibility dengan tujuh fitur](media/settings-menu-access-restrictions.png)

1. Ketujuh fitur
2. Tombol merah Clear Filters pada setiap baris

| Fitur | Apa yang dikendalikannya (dibaca dari kode produk) |
|---|---|
| **Default Employee View** | Apakah orang yang bukan manajer pelaporan dan tidak memiliki izin *view employee* melihat entri menu **Employee → Employees** dan dapat membuka daftar karyawan. |
| **Default Employee Detailed View** | Apakah orang seperti itu dapat membuka halaman profil karyawan lain. |
| **Can view Gender Chart**, **Can view Department Chart**, **Can view Employees Chart** | Apakah orang tersebut melihat grafik-grafik itu pada Dashboard. |
| **Can view Birthdays** | Apakah orang tersebut melihat kartu Birthdays pada Dashboard. |
| **Profile Edit Access** | Siapa yang boleh mengedit profilnya sendiri. Baris ini hanya muncul selama **Restrict Profile Edit** aktif di System Preferences. |

Orang yang memegang izin yang sesuai, dan manajer pelaporan, tidak pernah dikunci keluar oleh aturan-aturan ini; aturan hanya membatasi semua orang lainnya. Jika sebuah fitur tidak memiliki aturan sama sekali, setiap karyawan dapat menggunakannya.

Klik baris untuk membukanya.

![Aturan Default Employee View terbuka](media/settings-menu-access-form.png)

1. Fiturnya
2. Tombol Clear Filters-nya
3. Sakelar Restrict All
4. Penjelasannya
5. Bidang-bidang filter

- **Restrict All** mematikan fitur untuk semua pengguna normal.
- Di bawahnya, catatan biru menjelaskan aturannya: *only the employees selected in any of the fields will have access; if none are selected, the feature is available to all normal users and employees.* Bidang-bidangnya adalah **Employee, Job Position, Department, Work Type, Employee Type, Job Role, Company, Shift, Tags, Groups, Permissions**, dan **Exclude Employees**. Seseorang mendapat akses jika cocok dengan **salah satu** nilai yang Anda pilih pada bidang mana pun.
- Di perusahaan contoh, Default Employee View memiliki kelima departemen terpilih (Engineering, Design, Sales, Finance, People), yang dalam praktiknya membiarkan semua orang yang bekerja di departemen menggunakannya.
- Tombol merah **Clear Filters** (2) menghapus seluruh aturan untuk fitur tersebut.

Tidak ada **tombol Save**. Dibaca dari kode halaman: aturan tersimpan seketika Anda mengubah pilihan atau sakelar Restrict All, dan Clear Filters langsung tersimpan. Anggap halaman ini langsung berlaku.
