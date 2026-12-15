# **Permintaan**

**Requests** adalah tempat karyawan meminta perubahan shift atau work type, dan tempat HR meminta dokumen.

Buka **Employee → Requests**. Semua orang dapat membuka halaman ini. Ada empat tab.

## **Shift Requests**

![Tab Shift Requests dengan pencarian, filter, create, dan tombol persetujuan](media/requests-shift-requests.png)

1. Tab-tab
2. Pencarian, filter, actions, dan Create
3. Legenda status
4. Aksi baris

Karyawan meminta pindah ke shift lain untuk suatu periode, dan manajernya menyetujui atau menolak. Kolomnya adalah Employee, Requested Shift, Previous/Current Shift, Requested Date, Requested Till, Status, dan Actions. Status barisnya adalah **Requested**, **Approved**, **Rejected**, dan **Canceled**. Chip berwarna di atas tabel memfilter menurut status.

Ikon pada kolom Actions menyetujui (centang hijau), menolak (merah), menggandakan, mengedit, dan menghapus permintaan.

![Formulir Create Shift Request](media/requests-shift-request-form.png)

1. Employee dan Requesting Shift
2. Tanggal-tanggal
3. Description
4. Permanent Request
5. Save

Aktifkan **Permanent Request** untuk perubahan tanpa tanggal akhir. Reporting manager, dan orang dengan izin yang sesuai, menyetujui atau menolak permintaan.

::: info Setelah 2.4.0: apa yang dilakukan persetujuan
Dibaca dari sumber 2 Desember 2026. Menyetujui permintaan tidak lagi langsung menulis ulang shift pada Work Information karyawan. Permintaan dengan tanggal menempatkan shift yang diminta pada **roster** untuk setiap hari dari tanggal mulai (atau hari ini, bila lebih lambat) hingga tanggal akhir, dan memberitahu karyawan, misalnya "Your shift changes to Evening Shift from 14:00 to 22:00". Bila permintaan menyebut rekan untuk ditukar, rekan itu mendapat shift lama peminta pada hari yang sama. Menolak, membatalkan, atau menghapus permintaan menghapus hari roster tersebut kembali. Permintaan **permanen** tetap memindahkan shift karyawan di Work Information, tetapi hanya ketika tanggal mulainya tiba, dan memindahkannya kembali bila permintaan ditarik. Hari yang ditetapkan planner secara manual pada roster tidak pernah ditimpa oleh permintaan. Lihat [Shift Roster](/hr-id/functional/v2/employee/work-schedules#shift-roster).
:::

## **Shift Allocations**

![Tab Shift Allocations](media/requests-shift-allocations.png)

1. Tab-tab
2. Toolbar
3. Legenda status
4. Permintaan

Tab ini menampung permintaan dari rekan yang meminta Anda menggantikan atau mengambil alih shift mereka.

## **Work Type Requests**

![Tab Work Type Requests](media/requests-work-type-requests.png)

1. Tab-tab
2. Toolbar
3. Legenda status
4. Permintaan

Konsep yang sama untuk work type, misalnya pindah dari *Work From Office* ke *Work From Home*.

![Formulir Create Work Type Request](media/requests-work-type-request-form.png)

1. Employee dan Requesting Work Type
2. Tanggal-tanggal
3. Description
4. Permanent Request
5. Save

## **Document Requests**

![Tab Document Requests dikelompokkan per jenis dokumen](media/requests-document-requests.png)

1. Tab-tab
2. Toolbar
3. Expand All dan Collapse All
4. Kelompok dokumen
5. Aksi untuk unggahan satu karyawan

HR menggunakan tab ini untuk meminta dokumen kepada orang, seperti paspor atau kartu PAN. Setiap permintaan dikelompokkan per jenis dokumen. Karyawan mengunggah file terhadap permintaannya sendiri. HR kemudian melihat, menyetujui, atau menolaknya. Penolakan memerlukan alasan. Statusnya adalah **Requested**, **Approved**, dan **Rejected**.

![Formulir Create Document Request](media/requests-document-request-form.png)

1. Title
2. Employee
3. Format dan Max Size in MB
4. Description
5. Save

Format dapat berupa Any, PDF, TXT, DOCX, XLSX, JPG, PNG, atau JPEG. Dokumen yang sama muncul pada tab **Documents** setiap karyawan.
