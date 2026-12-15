# **Periode Cuti Terbatas**

Periode terbatas memblokir permohonan cuti untuk rentang tanggal tertentu, misalnya tutup buku akhir tahun.

Periode terbatas memblokir permohonan cuti untuk rentang tanggal tertentu, misalnya tutup buku akhir tahun. Periode ini hanya menghentikan permohonan cuti. Permohonan alokasi tidak terpengaruh.

Buka **Leave → Restricted Leave Periods**.

![Daftar Periode Cuti Terbatas dengan pencarian, filter, aksi, buat, kolom departemen dan jabatan, serta aksi baris](media/restricted-list.png)

1. Pencarian
2. Filter dan Aksi
3. Buat
4. Pilih
5. Kolom Departemen dan Jabatan
6. Aksi baris

Kolomnya adalah Title, Start Date, End date, Department, Job Position, dan Description. Periode yang mencakup beberapa departemen mencantumkan semuanya. **Actions** berisi opsi massal. Centang baris yang Anda inginkan (atau gunakan **Select** untuk memilih semuanya), lalu pilih **Delete** untuk menghapus semua periode yang dicentang sekaligus.

## **Buat periode terbatas**

![Formulir Buat Hari Terbatas](media/restricted-create-form.png)


*Formulir Buat Hari Terbatas.*

- **Title** — nama singkat periode tersebut, misalnya "Tutup Buku Akhir Tahun".
- **Start date** dan **End date** — tanggal-tanggal di mana cuti tidak dapat diajukan. Tanggal akhir tidak boleh lebih awal dari tanggal mulai.
- **Department** — satu atau lebih departemen yang dibatasi.
- **Job Position** — opsional. Pilih untuk membatasi jabatan tertentu. Daftarnya menawarkan jabatan yang **tidak** berada di departemen yang Anda pilih, dan diperbarui saat Anda menambah atau menghapus departemen.
- **Exclude Leave Types** — jenis cuti yang masih dapat diajukan selama periode tersebut, sebagai pengecualian.
- **Description** — alasan pembatasan.

- Dengan **hanya departemen**, semua orang di departemen tersebut dibatasi.
- Dengan **jabatan dipilih**, hanya orang yang memegang salah satu jabatan tersebut yang dibatasi. Berada di departemen tidak cukup dengan sendirinya. Beginilah perilaku kodenya. Ini mungkin bukan yang Anda harapkan, karena pemilih menyembunyikan jabatan milik departemen yang dipilih.

Secara default, periode terbatas memblokir **semua** jenis cuti untuk orang yang dicakupnya. **Exclude Leave Types** adalah satu-satunya cara membuka pengecualian.

![Detail periode terbatas dengan tanggal, departemen, dan deskripsinya](media/restricted-detail.png)

1. Judul
2. Kolom-kolom
3. Edit dan Delete

Karyawan yang mencoba mengirim permohonan melintasi periode terbatas melihat *You cannot request leave for this date range. The requested dates are restricted. Please contact admin.* Pemeriksaan dilakukan saat permohonan dibuat atau diedit, untuk orang yang mengajukannya, sehingga manajer yang menambahkan permohonan untuk orang lain juga tunduk padanya. Superuser dikecualikan. Cuti yang disetujui sebelum periode dibuat tidak disentuh. Menghapus periode langsung mencabut blokir.
