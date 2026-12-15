# **Konfigurasi Karyawan**

**Konfigurasi** menampung daftar-daftar yang digunakan modul Karyawan, seperti shift, work type, employee type, dan tag. Halaman ini juga membahas pengaturan di luar menu Karyawan yang mengubah perilaku karyawan.

## **Sembilan tab**

Buka **Employee → Configuration**. Ada sembilan tab.

| Tab | Isinya |
|---|---|
| Shift | Nama shift dan waktu toleransi (grace time) mereka |
| Shift Schedule | Waktu mulai dan selesai harian untuk setiap shift |
| Rotating Shift | Pola yang bergantian antar shift |
| Work Type | Nama Work Type seperti Work From Office atau Remote |
| Rotating Work Type | Pola yang bergantian antar work type |
| Employee Type | Kategori seperti Permanent, Temporary, atau Trainee |
| Employee Tags | Tag berwarna yang digunakan untuk mengelompokkan dan memfilter karyawan |
| Additional Info Fields | Kolom tambahan yang muncul di langkah dan kartu Additional Information setiap karyawan |
| Disciplinary Action Type | Template tindakan yang digunakan saat mencatat insiden |

![Tab Shift di Configuration](media/configuration-shift.png)

1. Tab-tab
2. Pencarian dan Create
3. Daftar shift
4. Ikon edit dan hapus

![Formulir Create Shift](media/configuration-shift-form.png)

1. Employee Shift
2. Grace Time
3. Save

**Grace Time** adalah seberapa lambat seseorang boleh absen masuk sebelum MAX HRMS menghitungnya terlambat. Grace time dibuat di modul Attendance.

![Tab Shift Schedule menampilkan shift dengan hari-harinya](media/configuration-shift-schedule.png)

1. Tab-tab
2. Pencarian dan Create
3. Setiap shift dengan hari kerja, waktu mulai, waktu selesai, jam kerja minimum, dan auto check out

![Tab Employee Tags](media/configuration-employee-tags.png)

1. Tab-tab
2. Pencarian dan Create
3. Tag-tag dengan warnanya

![Formulir Create Employee Tag](media/configuration-employee-tag-form.png)

1. Title
2. Color
3. Save

![Tab Disciplinary Action Type](media/configuration-disciplinary-action-type.png)

1. Tab-tab
2. Pencarian dan Create
3. Tipe tindakan dengan jenisnya dan pengaturan blokir login

![Formulir Create Action Type](media/configuration-action-type-form.png)

1. Title
2. Action Type
3. Save

*Action type-nya adalah Warning, Suspension, atau Dismissal.*

Salinan lokal sebelumnya disertakan dengan First Warning, Last Warning, One Month Suspension, dan Dismissal, dan hanya Dismissal yang memiliki Login Block aktif. Perusahaan contoh memiliki enam miliknya sendiri: Verbal Warning, Written Warning, dan Final Written Warning (tipe Warning), Short Suspension dan Suspension with Login Block (tipe Suspension), serta Dismissal for Cause (tipe Dismissal). Hanya Suspension with Login Block yang memiliki Login Block aktif.

Tab **Additional Info Fields** mencantumkan kolom karyawan tambahan. Setiap baris memiliki label, tipe (Text, Number, Date, Dropdown, Yes / No, Long Text, atau File Upload), apakah wajib diisi, urutannya, dan apakah aktif. Perusahaan contoh memiliki sembilan, misalnya Badge number (wajib), Parking spot, T-shirt size, dan Forklift certification expires, serta satu kolom nonaktif (Locker number).

![Tab Additional Info Fields dengan sembilan kolom, tipenya, apakah wajib, urutannya, dan apakah aktif](media/configuration-additional-info-fields.png)

1. Tab-tab
2. Pencarian dan Create
3. Tabel
4. Kolom Required
5. Kolom Active

Klik **Create** untuk menambah kolom. Jendela memiliki dua langkah.

![Jendela Create Additional Info Field dengan label, tipe, teks bantuan, pratinjau, dan saklar Required dan Active](media/configuration-additional-info-field-form.png)

1. Dua langkah
2. Label
3. Type
4. Help Text
5. Required
6. Active
7. Next

Pada langkah pertama, **Field**, Anda memberi kolom **Label**, memilih **Type**-nya (Text, Long Text, Number, Date, Dropdown, Yes / No, atau File Upload), dan menambahkan **Help Text** opsional. **Preview** menunjukkan bagaimana kolom akan terlihat pada formulir karyawan. Aktifkan **Required** agar orang wajib mengisinya, dan nonaktifkan **Active** untuk menyembunyikan kolom tanpa menghapusnya. **Next** melanjutkan ke langkah kedua, **Order**, di mana Anda menempatkan kolom di antara yang lain (kami tidak membuka langkah ini, karena butuh label dulu dan kami tidak menyimpan apa pun). Kolom tanpa label tidak dapat dilanjutkan: jendela meminta satu. Kolom yang ditambahkan di sini muncul pada setiap karyawan: sebagai langkah Additional Information pada formulir dan sebagai kartu Additional Information pada profil.

Tab **Rotating Shift**, **Work Type**, **Rotating Work Type**, dan **Employee Type** bekerja dengan cara yang sama: daftar, tombol **Create**, dan ikon edit serta hapus pada setiap baris. Rotating shift menyebut dua atau lebih shift yang dipertukarkan, dan rotating work type menyebut dua atau lebih work type.

## **Pengaturan yang memengaruhi karyawan**

Ini berada di **Settings**, bukan di menu Employee. Buka **Settings → General → System Preferences**.

![System Preferences dengan awalan badge dan saklar login dan profil](media/settings-badge-prefix.png)

1. Prefix for badge IDs
2. Restrict Login Account
3. Restrict Profile Edit

- **Prefix** adalah teks yang ditambahkan di depan setiap Badge ID baru. Perusahaan contoh menggunakan `LW-`, sehingga orang baru mendapatkan Badge ID seperti LW-0039.
- **Restrict Login Account** memungkinkan administrator memblokir dan membuka blokir login karyawan. Ini mengaktifkan aksi **Block / Un-Block Account** pada profil. Aktif pada perusahaan contoh, itulah sebabnya **Block Account** tampil pada menu profil di atas.
- **Restrict Profile Edit** mencegah karyawan mengedit detail profilnya sendiri.

![Pengaturan Work Information Tracking dan Default Export Access](media/settings-work-info-tracking.png)

1. Work Information Tracking
2. Tracking Fields
3. Default Export Access

- **Work Information Tracking** menyimpan catatan riwayat setiap kali informasi kerja berubah. **Tracking Fields** memilih kolom mana yang dihitung. Kosongkan untuk melacak semuanya.
- **Default Export Access** memungkinkan setiap pengguna di perusahaan mengekspor data dari modul mana pun.
