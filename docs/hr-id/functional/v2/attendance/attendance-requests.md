# **Permintaan Kehadiran**

Permintaan Kehadiran adalah tempat untuk memperbaiki data kehadiran yang salah atau hilang.

![Daftar Permintaan Kehadiran](media/attendance-requests.png)

*Permintaan Kehadiran: koreksi yang menunggu ditinjau.*

**Attendance → Attendance Requests** adalah tempat untuk memperbaiki data kehadiran yang salah atau hilang. Halaman ini memiliki dua tab dengan hitungan: **Requested Attendances** (permintaan yang menunggu ditinjau, milik Anda sendiri dan tim Anda) dan **All Attendances** (semua yang dapat Anda lihat, dengan ikon pensil edit pada baris yang boleh Anda ubah). Legenda berwarna menandai baris **Bulk-Requests**, **Not Validated**, dan **Validated**. Dalam sebuah permintaan, kolom yang diubah ditandai sorotan.

## **Membuat permintaan**

![Formulir Permintaan Kehadiran](media/attendance-request-create.png)

*Meminta koreksi.*

**Create** membuka formulir **Attendance Request**: karyawan (diri sendiri, atau tim Anda jika Anda manajer atau memiliki izin), tanggal kehadiran, shift, tanggal dan waktu check-in dan check-out, jenis kerja, jam kerja, **Request Description**, dan batch opsional. Apa yang terjadi selanjutnya bergantung pada apakah hari tersebut sudah memiliki data kehadiran:

- **Sudah ada.** Permintaan menjadi **permintaan pembaruan**. Nilai yang diusulkan disimpan di samping nilai asli, dan kehadiran ditandai sebagai diminta. Manajer pelapor karyawan diberitahu.
- **Belum ada.** Data kehadiran nyata **langsung dibuat** dengan nilai yang diminta, belum tervalidasi, dan ditandai sebagai diminta. Jadi data tersebut juga muncul di My Attendances (sebagai **Requested**) dan di Attendance To Validate.
- **Create Bulk** mengubah formulir menjadi **From Date** dan **To Date** dengan satu set waktu, dan membuat satu permintaan untuk setiap tanggal valid dalam rentang tersebut. Tanggal yang sudah memiliki kehadiran menjadi permintaan pembaruan. Tanggal di masa depan, atau tanggal akhir sebelum tanggal awal, ditolak. Baris ini membawa tanda **Bulk-Requests**.

## **Meninjau**

![Pop-up peninjauan permintaan](media/request-review.png)

*Pop-up peninjauan, membandingkan nilai saat ini dan nilai yang diminta.*

Mengklik permintaan membuka pop-up **Validate Attendances Request** dengan karyawan dan tabel **Field / Current Value / Requested Value** yang hanya mencantumkan **kolom yang berubah**, deskripsi, dan panah untuk berpindah antar permintaan.

- **Approve** (untuk manajer pelapor, atau siapa pun dengan `attendance.change_attendance`) menerapkan nilai yang diminta, menandai kehadiran sebagai tervalidasi, mencatat **Approved By**, dan menghitung ulang lembur serta tanda keterlambatan dan kepulangan awal. Karyawan dan manajernya diberitahu. Tombol ini nonaktif untuk permintaan Anda sendiri kecuali Anda superuser.
- **Reject** (tanda silang merah, untuk pemegang izin dan manajer) menghapus permintaan dan memberitahu karyawan. Lihat catatan di bawah tentang permintaan pembuatan yang ditolak.
- **Edit** mengubah nilai yang diusulkan (manajer, pemegang izin, atau karyawan yang membuat permintaan).
- **Bulk Approve** dan **Bulk Reject** pada tab bertindak pada baris yang dicentang dan menampilkan ringkasan berhasil/gagal. Permintaan Anda sendiri dilewati.

::: warning Menolak permintaan yang membuat kehadiran
Menolak permintaan yang membuat kehadiran baru tidak menghapus kehadiran tersebut. Baris tetap ada sebagai kehadiran biasa yang belum tervalidasi dengan waktu yang diusulkan, dan HR harus menghapusnya secara manual jika salah.
:::

Karyawan juga dapat mengakses permintaan mereka dari tab **Attendance** pada profil mereka sendiri (**Requested Attendances**, **Validate Attendances**, dan **All Attendances**), dan tab **Penalty Account** mencantumkan penalti apa pun (lihat [Melihat penalti Anda sendiri](/hr-id/functional/v2/attendance/late-early#seeing-your-own-penalties-employee-view)).
