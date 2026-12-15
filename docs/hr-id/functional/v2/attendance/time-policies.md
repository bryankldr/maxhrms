# **Kebijakan Waktu**

Kebijakan Waktu menampung grace time serta aturan untuk validasi otomatis dan persetujuan lembur.

**Attendance → Time Policies** memiliki dua tab: **Grace Time** dan **Validation Condition**.

## **Grace Time**

![Kebijakan Waktu, tab Grace Time](media/grace-time.png)

*Grace Time: toleransi sebelum absensi dihitung terlambat atau awal.*

Toleransi yang diizinkan sebelum check-in dihitung terlambat, atau check-out dihitung awal. Setiap grace time memiliki **Allowed Time** (HH:MM:SS), saklar **Applicable on clock-in** dan **Applicable on clock-out**, **Assigned Shifts**, **Default**, dan saklar **Active**. Grace time bawaan tercantum terpisah dari yang lain.

- **Create** (memerlukan `attendance.add_gracetime`) meminta Allowed Time, Allowed Clock-In (aktif secara bawaan), Allowed Clock-Out (nonaktif secara bawaan), Is default, **Company (wajib)**, dan Shifts. Hanya **satu** bawaan yang diperbolehkan, dan dua grace time tidak boleh memiliki waktu yang sama.
- Tindakan baris adalah **Assign shift** (ikon jam), **Edit**, dan **Remove**.
- Grace time yang ditetapkan ke shift selalu mengalahkan bawaan. Lihat [Absen Masuk dan Absen Pulang](/hr-id/functional/v2/attendance/clock-in-out) untuk aturan persisnya.
- Hanya grace time **bawaan yang aktif** yang digunakan oleh Monthly Summary, untuk melonggarkan jam minimum pada Present dan setengah hari.

## **Validation Condition**

![Kebijakan Waktu, tab Validation Condition](media/validation-condition.png)

*Validation Condition: batas untuk validasi otomatis dan persetujuan lembur.*

Menetapkan kapan kehadiran divalidasi dan lembur disetujui secara otomatis. Dapat ada **beberapa** kondisi: masing-masing berlaku untuk shift yang disebutkan, dan satu dengan **tanpa shift** ("All Shifts") mencakup setiap shift yang tidak punya sendiri. Satu shift hanya boleh berada di satu kondisi.

Kolomnya adalah **Minimum Worked Hours to Auto Approve** (hari yang lebih pendek dari ini tidak divalidasi otomatis; bawaan 00:00), **Maximum Worked Hours to Auto Approve** (hari yang lebih panjang dari ini tidak divalidasi otomatis), **Minimum Hour to Approve Overtime**, **Maximum Allowed Overtime Per Day**, **Auto Approve OT**, **Shifts**, dan **Company**. Minimum tidak boleh di atas maksimum. Lihat [Kehadiran](/hr-id/functional/v2/attendance/attendances) untuk cara penerapannya. Kolom daftar adalah **Shifts**, **Auto Validate From**, **Auto Validate Till**, **Min Hour To Approve OT**, **OT Cut-Off/Day**, dan **Auto Approve OT**. Membuat memerlukan `attendance.add_attendancevalidationcondition`. Halaman **Break Point** yang lama kini membuka tab ini.
