# **Log Check-in / Check-out**

Log Check-in / Check-out memiliki satu baris untuk setiap absensi individual.

![Log Check-in / Check-out](media/check-in-check-out-log.png)

*Log absensi: satu baris per absen masuk dan absen pulang.*

**Attendance → Check-in / Check-out Log** memiliki satu baris untuk setiap absensi individual, bukan satu per hari. Kolomnya adalah **Employee**, **Attendance Date**, **In Date**, **Check In**, **Check Out**, **Out Date**, dan **Duration** (HH:MM:SS). Log ini berguna untuk melihat waktu persis, termasuk beberapa absensi dalam sehari, dan untuk menemukan absensi tanpa check-out. Absensi yang tidak pernah ditutup memiliki check-out **None** dan durasi yang berjalan tanpa henti (misalnya 331:46:24), dan barisnya disorot. Anda melihat absensi Anda sendiri dan tim Anda. Pengguna dengan `attendance.view_attendanceactivity` melihat semua orang.

Pencarian dan panel filter (tanggal kehadiran, waktu masuk dan keluar, tanggal, nama atau badge, departemen, dan lainnya) mempersempit daftar. Group By menawarkan 13 kolom, termasuk pengelompokan bertingkat. Mengklik baris membuka pop-up **Details** dengan tanggal, hari, waktu, durasi, shift, dan jenis kerja.

Menu **Actions** memiliki **Export**, serta **Import** dan **Delete** massal untuk orang yang boleh menghapus aktivitas (`attendance.delete_attendanceactivity`, atau manajer pelapor untuk Import).
