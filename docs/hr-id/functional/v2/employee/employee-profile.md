# **Profil Karyawan**

**Profil karyawan** menampung semua tentang satu orang: informasi pribadi, kerja, dan bank, dokumen, catatan, dan riwayat. Klik nama pada daftar **Employees** untuk membukanya.

Klik nama pada daftar untuk membuka profil. Setiap orang punya satu, dan modul lain menambahkan tabnya sendiri.

![Tab About profil karyawan dengan informasi pribadi, kerja, dan bank](media/profile-about.png)

1. Header
2. Gigi Actions
3. Bilah tab
4. Personal Information
5. Work Information
6. Bank Information

Di bawah Bank Information, kartu **Additional Information** menampilkan kolom tambahan perusahaan (yang bertanda "Badge number" wajib diisi).

![Kartu Additional Information pada tab About dengan nilai untuk setiap kolom](media/profile-additional-information.png)

1. Kartu Additional Information

*Mencantumkan setiap kolom tambahan dengan nilainya; kolom yang tidak diisi siapa pun tertulis Not set.*

Header menampilkan foto, nama, Badge ID, posisi jabatan, departemen, email, dan telepon. Titik berwarna pada foto menunjukkan apakah orang tersebut sedang online. Karyawan yang diarsipkan mendapat pita sudut bertuliskan **Archived**. Bilah tab panjang; tombol tiga titik di ujungnya membuka tab yang tidak muat.

Banyak item di Work Information adalah tautan. Klik departemen, posisi jabatan, shift, employee type, reporting manager, work type, atau perusahaan untuk melompat ke ringkasan singkat.

## **Menu Actions**

![Menu Actions profil](media/profile-actions-menu.png)

1. Gigi
2. Menunya

*Menunya berisi Edit, Export Individual Data, Allocations, Send Mail, Send password reset link, Reset Password, Send Invitation, Archive, Delete, dan Block Account.*

| Aksi | Fungsinya |
|---|---|
| Edit | Membuka formulir tiga langkah untuk orang ini. |
| Export Individual Data | Mengekspor catatan orang ini dari modul lain (kehadiran, cuti, dan lainnya). |
| Allocations | Membuka jendela alokasi untuk kebijakan cuti, aset, tunjangan, dan potongan. |
| Send Mail | Mengirim email ke karyawan. |
| Send password reset link | Mengirim email tautan "lupa kata sandi" standar. |
| Reset Password | Membuat kata sandi acak baru dan menampilkannya sekali. |
| Send Invitation | Mengirim email tautan agar karyawan dapat mengatur kata sandinya sendiri. |
| Archive / Un-Archive | Menghapus atau memulihkan karyawan. |
| Delete | Menghapus karyawan. |
| Block / Un-Block Account | Menghentikan atau memulihkan login. Hanya muncul bila *Restrict Login Account* aktif. |

Menu memerlukan izin *change employee*. Karyawan yang melihat profilnya sendiri melihat menu lebih kecil dengan **Edit Profile** dan **Send password reset link**, kecuali perusahaan mengaktifkan *Restrict Profile Edit*. Ini juga yang dibuka oleh **My Profile**.

![Jendela alokasi untuk satu karyawan](media/profile-allocations.png)

1. Daftar bagian
2. Login Access
3. Bilah kelengkapan profil
4. Bagian kebijakan cuti, aset, tunjangan, dan potongan

Jendela Allocations juga menunjukkan seberapa lengkap profilnya (informasi pribadi, kerja, dan bank) dan memiliki saklar **Login Access**. Detailnya dibahas terpisah.

![Konfirmasi reset kata sandi](media/profile-reset-password-confirm.png)

1. Peringatan
2. OK

*Peringatannya berbunyi: "This will immediately invalidate the current password. Continue?"*

Setelah Anda menekan **OK**, jendela **Password Reset** menampilkan kata sandi baru dengan tombol salin. Tertulis "Copy these now — they will not be shown again." dan menawarkan **Include username** dan **Download CSV**. Jendela ini dibaca dari kode produk; kami tidak menangkapnya.

![Jendela Send Mail untuk satu karyawan](media/profile-send-mail.png)

1. Also send to
2. Subject
3. Template
4. Message Body
5. Attachments
6. Send Mail

![Jendela Export Data untuk satu karyawan](media/profile-export-individual.png)

1. Tipe catatan
2. Kolom yang tersedia
3. Urutan ekspor
4. Rentang tanggal dan tombol Export

## **Tab-tab**

| Tab | Apa yang ditemukan di sana |
|---|---|
| About | Informasi pribadi, kerja, dan bank. |
| Work Type & Shift | Permintaan dan penugasan untuk work type dan shift. |
| Groups & Permissions | Grup izin yang dimiliki orang tersebut. |
| Note | Catatan HR dan manajer. |
| Documents | Dokumen yang diminta dan diunggah oleh karyawan. |
| Mail Log | Setiap email yang dikirim ke karyawan. |
| History | Log perubahan di semua model. |
| Scheduled Interviews, Leave, Performance, Onboarding, Asset, Attendance, Penalty Account, Payroll, Allowance & Deduction, Bonus Points, Projects | Ditambahkan oleh modul lain. Hanya muncul bila modul tersebut terinstal. |

![Tab Work Type and Shift dengan lima sub-tab](media/profile-work-type-shift.png)

1. Bilah tab
2. Lima sub-tab
3. Create

*Sub-tabnya adalah Work Type Request, Rotating Work Type, Shift Request, Shift Allocation, dan Rotating Shift.*

![Tab Groups and Permissions](media/profile-groups-permissions.png)

1. Bilah tab
2. Pemberitahuan perusahaan
3. Employee Permissions
4. Groups dengan tombol Add

Grup dan izin ditampilkan untuk perusahaan tempat Anda bekerja. Tab ini terlihat oleh karyawan, manajer pelapornya, dan administrator, tetapi hanya superuser yang dapat mengubahnya. Pada workspace demo akun administrator (Maya Chen) melihat tab ini pada setiap profil, sementara login HR Manager melihatnya pada profilnya sendiri tetapi tidak pada rekan kerjanya. Tangkapan layar menampilkan grup HR Manager pada profil Daniel Okafor.

![Tab Note dengan tiga catatan tersimpan](media/profile-notes.png)

1. Bilah tab
2. Kotak catatan
3. Catatan tersimpan

Ketik catatan dan tekan Enter untuk menyimpannya. Anda dapat melampirkan file dan menghapus catatan nanti. Karyawan tidak melihat catatannya sendiri kecuali mereka superuser.

![Tab Mail Log](media/profile-mail-log.png)

1. Bilah tab
2. Email dengan statusnya

![Tab History dengan filter dan daftar aktivitas](media/profile-history.png)

1. Bilah tab
2. Filter untuk model, tanggal, dan urutan
3. Riwayat aktivitas

History mencantumkan apa yang berubah, siapa yang mengubahnya, kapan, dan alasan yang Anda ketik di jendela "Why this change?". Pilih model dari drop-down pertama, seperti Work Information, untuk mempersempit. Kolom informasi kerja mana yang dicatat diatur di [Pengaturan yang memengaruhi karyawan](/hr-id/functional/v2/employee/configuration).
