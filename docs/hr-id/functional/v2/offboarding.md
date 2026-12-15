# **Offboarding**

Modul Offboarding menangani proses keluar karyawan: surat pengunduran diri, masa pemberitahuan (notice period), tugas yang harus diselesaikan sebelum mereka pergi (serah terima, wawancara, penyelesaian akhir, pengembalian aset), dan langkah terakhir mengarsipkan karyawan. Ditemukan di sidebar di bawah **Offboarding**, dengan tiga submenu: **Dashboard**, **Resignation Letters**, dan **Exit Process**. Satu halaman, **Offboarding Rules**, berada di bawah **Settings → Offboarding**.

Aksesnya campuran, dan menu muncul untuk lebih banyak orang daripada yang Anda kira:

- Menu **Offboarding** ditampilkan kepada siapa pun dengan izin pada modul, kepada siapa pun yang mengelola offboarding, tahap, atau tugas, dan kepada karyawan yang sedang dalam proses offboarding.
- **Dashboard** memerlukan `offboarding.view_offboarding`.
- **Resignation Letters** memerlukan dua hal: pengaturan **Allow Resignation Request** aktif, dan `offboarding.view_resignationletter`.
- **Exit Process** tidak memiliki kondisi sendiri, sehingga tampil setiap kali menu induknya tampil.

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0. Tidak ada versi lama bab ini untuk dibandingkan, sehingga ditulis dari kode produk 2.4.0. Tangkapan layar berasal dari perusahaan demo, "Lakeside Works Inc.", masuk sebagai administrator HR. Hampir setiap layar juga diperiksa di layar: dashboard, daftar Resignation Letters, ikon barisnya, formulir pembuatan, pop-up detail, panel komentar, dan dialog Approve, Reject, serta Cancel Request, tab di profil karyawan, daftar dan tampilan kartu Exit Process, wizard Create Offboarding, formulir tahap, tugas, dan Add Employee, panel Notes, dan halaman Offboarding Rules. Apa yang terjadi setelah Anda mengirim dialog **Change the Designations** dibaca dari kode produk dan tidak dijalankan.
:::

## **Apa yang baru di 2.4.0**

Bab ini ditulis dari awal untuk 2.4.0. Dibandingkan dengan halaman sebelumnya untuk modul ini, kini mencakup:

- **Resignation Letters**, alur kerja lengkap: membuat surat, menyetujui atau menolaknya, membatalkannya, komentar, notifikasi, dan tab **Resignation** pada profil karyawan sendiri. Memerlukan pengaturan **Allow Resignation Request** aktif. Lihat [Resignation Letters](/hr-id/functional/v2/offboarding/resignation-letters).
- **Dashboard** dengan empat kartu, pipeline offboarding, enam grafik, pelacak notice period, dan panel aset yang belum dikembalikan. Lihat [Offboarding Dashboard](/hr-id/functional/v2/offboarding/dashboard).
- **Exit Process** sebagai daftar dan sebagai kartu, wizard dua langkah untuk membuat offboarding, tipe tahap, kolom tugas, catatan, dan pop-up urutan tahap. Lihat [Exit Process](/hr-id/functional/v2/offboarding/exit-process).
- **Mengarsipkan.** Memindahkan karyawan ke tahap berjenis **Archived** mematikan catatan karyawan dan login mereka, dan **Un Archive** mengembalikan mereka.
- **Tugas wajib** yang memblokir perpindahan ke tahap lain, dan **Show managing records** untuk menyerahkan peran manajer orang yang keluar.

## **Bagaimana modul ini tersusun**

1. **Surat pengunduran diri** diajukan karyawan dan disetujui atau ditolak oleh seseorang dengan izin. Menyetujuinya memasukkan karyawan ke dalam offboarding.
2. **Offboarding** adalah program keluar bernama, misalnya "Exit 2026". Ia memiliki manajer, status, dan pipeline **tahap (stage)**.
3. **Tahap** memiliki tipe: Notice period, Interview, Work handover, FnF Settlement, Other, atau Archived. Karyawan berpindah dari tahap ke tahap.
4. **Tugas** dimiliki tahap (misalnya "Kembalikan laptop") dan ditugaskan ke karyawan. **Notes** mencatat apa yang ditulis manajer.
5. [Dashboard](/hr-id/functional/v2/offboarding/dashboard) melaporkan semua ini, dan [Offboarding Rules](/hr-id/functional/v2/offboarding/rules) mengatur sakelar pengunduran diri dan notice period default.

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [Offboarding Dashboard](/hr-id/functional/v2/offboarding/dashboard) | **Offboarding → Dashboard** | Angka keluar, pipeline, grafik, dan pelacak notice |
| [Resignation Letters](/hr-id/functional/v2/offboarding/resignation-letters) | **Offboarding → Resignation Letters** | Mengajukan, menyetujui, menolak, atau membatalkan pengunduran diri |
| [Exit Process](/hr-id/functional/v2/offboarding/exit-process) | **Offboarding → Exit Process** | Karyawan yang bergerak melalui tahap keluar, dengan tugas dan catatan |
| [Offboarding Rules](/hr-id/functional/v2/offboarding/rules) | **Settings → Offboarding → Offboarding Rules** | Mengizinkan permintaan pengunduran diri dan mengatur notice period default |

## **Apa yang terjadi otomatis**

Sangat sedikit. Menambahkan karyawan ke offboarding mencatat notice period dan melacak tugas, dan satu hal bersifat otomatis: **memindahkan karyawan ke tahap bertipe Archived melalui dropdown mengarsipkan mereka**. Catatan karyawan ditandai tidak aktif dan login mereka dimatikan. Lihat [Apa yang dilakukan tahap Archived](/hr-id/functional/v2/offboarding/exit-process#what-the-archived-stage-does).

- Menyetujui surat pengunduran diri menambahkan karyawan ke offboarding yang dipilih. Ia tidak menugaskan tugas dan tidak mengarsipkan siapa pun.
- Modul ini **tidak mengirim email otomatis** dan tidak memiliki **pekerjaan terjadwal**. Tidak ada yang memindahkan karyawan ketika notice period mereka berakhir.
- Tidak ada tautan ke Payroll untuk penyelesaian akhir, dan tidak ada pengingat otomatis untuk mengembalikan aset. Panel **Unreturned Assets** pada dashboard hanya mencantumkan apa yang masih dipegang.

## **Siapa dapat melakukan apa**

- **Menu Offboarding**: izin offboarding apa pun, mengelola offboarding, tahap, atau tugas, atau sedang dalam proses offboarding.
- **Dashboard**: `offboarding.view_offboarding`.
- **Resignation Letters**: pengaturan aktif plus `view_resignationletter` untuk melihat daftar. Siapa pun dapat membuat suratnya sendiri selama pengaturan aktif.
- **Menyetujui, menolak, dan memutuskan pembatalan**: `change_resignationletter`.
- **Membatalkan atau meminta pembatalan surat**: hanya pemiliknya.
- **Menghapus surat**: `delete_resignationletter` (antarmuka juga memblokir surat Approved dan Cancellation Requested).
- **Komentar pada surat**: pemiliknya, manajer atasan pemilik, atau `change_resignationletter`.
- **Membuat offboarding**: `add_offboarding`. **Mengeditnya**: `change_offboarding` atau menjadi manajernya. **Menghapusnya**: `delete_offboarding`.
- **Menambah tahap, mengurutkan ulang tahap**: `add_offboardingstage` atau menjadi manajer offboarding.
- **Menambah karyawan**: `add_offboardingemployee` atau mengelola offboarding.
- **Memindahkan karyawan antar tahap**: manajer tahap dan pengguna dengan `change_offboarding` atau `change_offboardingemployee`.
- **Mengarsipkan atau membatalkan arsip karyawan**: `employee.delete_employee`.
- **Menghapus karyawan offboarding**: `delete_offboardingemployee`.
- **Tugas**: membuat dengan `add_offboardingtask` atau menjadi manajer, menugaskan dengan `add_employeetask` atau menjadi manajer, menghapus dengan `delete_offboardingtask`.
- **Offboarding Rules**: `change_offboardinggeneralsetting` (dan `payroll.change_payrollgeneralsetting` untuk notice period).

Izin diberikan pada pengaturan Roles / Permissions, di mana aplikasi ini tercantum sebagai **Offboarding**.

## **Catatan tentang tangkapan layar**

- Tab **Resignation** pada profil hanya muncul pada profil karyawan sendiri. Karyawan membukanya dari menu pengguna, **My Profile**. Tangkapan layar itu diambil dengan masuk sebagai karyawan.
- Karyawan yang masuk tidak memiliki menu Offboarding sampai mereka berada dalam offboarding.
- Halaman Exit Process mengingat tab terakhir dan tampilan terakhir (daftar atau kartu), sehingga dapat terbuka pada offboarding atau tampilan yang berbeda dari yang Anda tinggalkan.
- Daftar Resignation Letters kadang terbuka dengan chip filter **Status: Requested** dan kadang dengan semua surat. Tangkapan layar daftar diambil dengan chip dibersihkan.
- Halaman berjudul **Resignations**, dan breadcrumb menampilkan nama halaman mentah (`offboarding-pipeline`, `resignation-requests-view`, `offboarding-rules-view`).
- Nama tahap berbeda pada demo ("Final Paycheck" menggantikan "FNF"), tetapi tipe tahapnya sama.
- Dashboard direkam dengan periode **This Year** agar setiap grafik memiliki data.
