# **Permohonan Cuti Kompensasi**

Cuti kompensasi adalah cuti yang diperoleh dari bekerja pada hari libur. Item menu hanya muncul ketika fitur diaktifkan.

Permohonan kompensasi memungkinkan karyawan yang bekerja pada hari ketika ia tidak diharapkan bekerja, misalnya hari libur, hari libur mingguan, atau hari tanpa shift, mengklaim cuti sebagai gantinya. Persetujuan menambahkan hari ke saldo **Jenis Cuti Kompensasi**. Karyawan kemudian mengambilnya dengan permohonan cuti biasa.

Item menu hanya ada ketika modul Absensi terinstal dan cuti kompensasi diaktifkan di [Aturan Cuti](/hr-id/functional/v2/leave/leave-rules). Jika tidak, item ini disembunyikan dan halaman menolak akses.

Buka **Leave → Compensatory Leave Requests**. Tab pertama adalah milik Anda. Tab kedua menampilkan milik semua orang, untuk HR dan untuk manajer, yang hanya melihat tim mereka.

![Permohonan cuti kompensasi dengan tab, pencarian, filter, buat, chip status, dan aksi baris](media/compensatory-list.png)

1. Tab
2. Pencarian
3. Filter
4. Buat
5. Chip status
6. Tanggal Absensi
7. Aksi baris

Kolomnya adalah Employee, Leave Type, Attendance Dates, Requested Days, dan Status. Created By, Description, dan Comment dapat diaktifkan.

## **Buat permohonan**

![Formulir buat permohonan cuti kompensasi dengan karyawan, absensi, dan deskripsi](media/compensatory-create-form.png)


*Formulir Buat Permohonan Cuti Kompensasi.*

- **Employee** — diri sendiri, atau, jika Anda manajer atau memiliki izin yang tepat, salah satu orang yang Anda kelola. Mengubah karyawan memperbarui daftar absensi di bawah.
- **Attendance** — hari-hari yang Anda kerjakan yang memenuhi syarat. Hanya hari yang **divalidasi** dalam absensi dan jatuh pada **hari non-kerja** dalam jadwal karyawan yang ditawarkan. Artinya hari libur, hari libur mingguan, atau hari tanpa shift terjadwal. Hari yang sudah menjadi bagian dari permohonan lain (yang belum ditolak) tidak ditawarkan lagi. Pilih satu atau lebih.
- **Description** — mengapa Anda mengklaim hari-hari tersebut.

Tidak ada kolom untuk jumlah hari. **Requested Days** dihitung dari hari yang Anda pilih: **1** untuk hadir satu hari penuh dan **0.5** untuk hadir setengah hari. Satu hari hanya dapat diklaim sekali.

## **Setujui atau tolak**

![Detail permohonan cuti kompensasi dengan tanggal absensi dan tombol Setujui serta Tolak](media/compensatory-detail.png)

1. Karyawan
2. Kolom-kolom
3. Tombol-tombol

**Approve** menambahkan hari ke saldo, membuatnya jika perlu, dan memberi tahu karyawan. **Reject** meminta alasan dan memberi tahu karyawan. Permohonan yang telah disetujui masih dapat ditolak, dan hari-hari kemudian dikembalikan. Permohonan yang disetujui tidak dapat diedit atau dihapus. Edit hanya berfungsi selama statusnya *Requested*, dan Delete berfungsi kecuali statusnya *Approved*.

Hari-hari berada di saldo **Jenis Cuti Kompensasi**, yang tampil sebagai kartu di Permohonan Cuti Saya selama saklar aktif. Dalam buku besar, persetujuan muncul sebagai baris **Balance updated**. Hanya ada satu jenis cuti kompensasi. Jenis ini muncul di Konfigurasi selama saklar aktif, dengan aksi **Assign**-nya dinonaktifkan.

Mematikan cuti kompensasi menyembunyikan item menu, kartu dasbor, dan jenis cuti. Permohonan yang sudah dibuat disimpan.
