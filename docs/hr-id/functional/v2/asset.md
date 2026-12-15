# **Aset**

Modul Asset melacak peralatan milik perusahaan: apa yang ada, berapa jumlah unitnya, siapa yang memegang masing-masing, berapa biayanya, kapan garansinya berakhir, dan seluruh siklus hidup permintaan → alokasi → pemeliharaan → pengembalian di sekitarnya, dengan riwayat lengkap setiap peristiwa untuk setiap aset. Modul ini ditemukan di sidebar di bawah **Assets**, dengan lima submenu: **Dashboard**, **Assets**, **Asset Batches**, **Requests & Allocation**, dan **Asset History**. Satu pengaturan, **Asset Rule**, berada di bawah **Settings → Assets**.

Akses berbasis izin, tetapi tidak seragam. **Requests & Allocation tidak memiliki gerbang izin pada entri sidebar-nya**, sehingga setiap karyawan dapat membukanya untuk melihat asetnya sendiri dan mengajukan permintaan. Empat submenu lainnya digerbang (lihat [Izin, secara singkat](/hr-id/functional/v2/asset#permissions-in-short)).

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0. Tangkapan layar berasal dari perusahaan demo, "Lakeside Works Inc.". Semua di sini diperiksa terhadap kode 2.4.0, dan setiap layar Asset juga dilihat pada demo yang berjalan. Dashboard direkam dengan periode **This Year**. Asset Renewal dan pop-up Reassign direkam setelah tanggal garansi satu aset yang dialokasikan dimajukan ke beberapa minggu mendatang, karena tidak ada aset teralokasi yang garansinya berakhir dalam 30 hari. Pada demo, formulir **Asset Return** yang dibuka dari tab Asset Allocation menampilkan **Add Fine** dan **Save** tetapi tanpa tombol **Add Report**. Teks menyebutkan Add Report ada pada formulir ini, seperti yang dibaca dari kode, sehingga tidak terlihat di layar.
:::

## **Apa yang baru di 2.4.0**

Jika Anda menggunakan versi lama, berikut perubahan yang akan Anda perhatikan lebih dulu.

- **Siklus hidup (lifecycle).** Setiap aset memiliki riwayat peristiwa per-aset (juga disebut ledger) dengan tile ringkasan, filter peristiwa, rentang tanggal, tabel, dan tampilan linimasa, serta detail tingkat unit.
- **Permintaan pemeliharaan (service request).** Tab **Service Request** baru, tombol **Request Service** pada **My Assets**, stepper status dengan log catatan, **History**, dan aturan satu permintaan terbuka per alokasi.
- **Asset Rule dan denda.** Pengaturan baru di bawah **Settings → Assets**, dan opsi **Add Fine** pada pengembalian (membutuhkan modul Payroll).
- **Laporan aset.** Catatan berjudul dengan berkas dapat dilampirkan pada aset dari formulir Update dan Return.
- **Unit.** Pop-up **Asset Items** memungkinkan Anda mengatur nomor seri dan status setiap unit, dan unit kini dapat berstatus **Lost**.
- **Aset kedaluwarsa tidak dapat dialokasikan.** Daftar Assets memiliki tombol status **Expired** dan menampilkan baris kedaluwarsa dengan warna merah.
- **Daftar Assets.** **Duplicate** untuk aset atau kategori, **Create Category** di **Actions**, pengelompokan, dan filter tersimpan.
- **Asset Renewal** kini dibuka dari menu **Actions** pada tab Asset Allocation dan menampilkan kolom **Days Left**.
- **Tab Asset Allocation.** Kumpulan kolom baru, pop-up **Details** alokasi, dan permintaan pengembalian.
- **Formulir Asset Request** dengan detailnya, dan tombol yang menghitam setelah keputusan.
- **Asset History** dikelompokkan menurut Asset, lalu Asset Item, dengan **Add level**, **Save**, dan pilihan kolom pada **Export**.
- **Profil karyawan.** Tab **Asset** baru.
- **Notifikasi.** Siapa yang diberi tahu saat permintaan disetujui/ditolak, dan saat permintaan pemeliharaan diajukan, selesai, atau ditolak. Alokasi langsung tidak mengirim apa pun.
- **Dashboard berubah.** Kartunya kini Total Assets (dengan chip status), Pending Requests, **Service Requests**, dan Warranty Expiring Soon. Tidak ada kartu Total Value. Hanya Pending Requests dan Recent Allocations yang mengikuti pemilih tanggal, dan setiap grafik adalah cuplikan kondisi saat ini.
- **Tabs.** Requests & Allocation kini memiliki empat tab, dengan **Service Request** ditambahkan, dan **My Assets** memiliki tombol **Request Service** menggantikan aksi Return per baris.
- **Pengembalian.** Pengembalian **Lost** menandai unit sebagai Lost. Pengembalian kerusakan minor atau mayor mengurangi jumlah aset (atau membuat aset satu-unit menjadi Not Available) tanpa mengubah label unit.

## **Bagaimana modul ini tersusun**

Buka **Assets** di sidebar. Submenu-nya adalah:

| Submenu | Untuk apa | Siapa yang melihatnya |
|---|---|---|
| Dashboard | Angka dan grafik inventaris | `asset.view_assetcategory` |
| Assets | Daftar aset, pembuatan aset, Lifecycle, impor dan ekspor | `asset.view_assetcategory` dan `asset.view_asset` |
| Asset Batches | Nomor batch yang mengelompokkan aset | `asset.view_assetlot` |
| Requests & Allocation | Aset Anda, permintaan, permintaan pemeliharaan, alokasi, dan pengembalian | Semua orang (tab Asset Allocation memerlukan `asset.view_assetassignment`) |
| Asset History | Setiap alokasi yang pernah dibuat | `asset.view_assetassignment` |

**Asset Rule** tidak ada di sidebar ini. Ia berada di bawah **Settings → Assets**.

Beberapa istilah dipakai di seluruh modul:

- **Asset** adalah model peralatan, misalnya model laptop, dengan satu atau lebih unit.
- **Asset item** (atau unit) adalah satu barang fisik, dengan nomor seri dan statusnya sendiri.
- **Batch** adalah label untuk aset yang dibeli bersama.
- **Allocation** adalah satu asset item yang diserahkan kepada karyawan, sampai dikembalikan.

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [Asset Dashboard](/hr-id/functional/v2/asset/dashboard) | **Assets → Dashboard** | Angka inventaris, grafik status dan umur, garansi yang akan kedaluwarsa |
| [Assets](/hr-id/functional/v2/asset/assets) | **Assets → Assets** | Daftar aset, pembuatan aset, unit, laporan, dan Lifecycle |
| [Asset Batches](/hr-id/functional/v2/asset/batches) | **Assets → Asset Batches** | Nomor batch yang mengelompokkan aset yang dibeli bersama |
| [Requests & Allocation](/hr-id/functional/v2/asset/requests-allocation) | **Assets → Requests & Allocation** | Permintaan aset, permintaan pemeliharaan, alokasi, dan pengembalian aset |
| [Asset Renewal](/hr-id/functional/v2/asset/renewal) | **Assets → Requests & Allocation → Actions → Asset Renewal** | Alokasi yang garansinya akan berakhir, dan Reassign |
| [Asset History](/hr-id/functional/v2/asset/history) | **Assets → Asset History** | Setiap alokasi yang pernah dibuat, dikembalikan atau tidak |
| [Asset Rule](/hr-id/functional/v2/asset/rule) | **Settings → Assets → Asset Rule** | Apakah pengembalian dapat menambahkan denda |

## **Izin, secara singkat**

- **Dashboard dan daftar Assets**: `asset.view_assetcategory` (daftar Assets sendiri juga memerlukan `asset.view_asset`).
- **Membuat, mengedit, menghapus aset**: `asset.add_asset`, `asset.change_asset`, `asset.delete_asset`. Penghapusan dibatasi lebih lanjut untuk aset yang tidak pernah dialokasikan. **Kategori** menggunakan `asset.add_assetcategory`, `change_assetcategory`, dan `delete_assetcategory`.
- **Asset Batches**: `asset.view_assetlot` untuk melihatnya, plus `add_`, `change_`, dan `delete_assetlot` untuk mengelolanya.
- **Lifecycle**: `asset.view_asset`.
- **Requests & Allocation**: tanpa gerbang. Semua orang melihat aset dan permintaan miliknya, dan manajer juga melihat milik garis laporannya.
- **Mengajukan permintaan untuk orang lain**: `asset.add_assetrequest`.
- **Menyetujui atau menolak permintaan**: `asset.add_assetassignment`. **Mengalokasikan langsung**: lihat tab Asset Allocation (`asset.view_assetassignment`) dan `asset.add_asset` untuk menyimpan.
- **Mencatat pengembalian, mengubah permintaan pemeliharaan, menambah catatan, menggunakan Asset Renewal dan Reassign**: `asset.change_assetassignment`.
- **Melihat tab Asset Allocation dan Asset History**: `asset.view_assetassignment`.
- **Impor**: `asset.add_asset`. **Ekspor**: akses ekspor pada model.
- **Asset Rule**: `asset.view_assetgeneralsetting` untuk melihatnya, `asset.change_assetgeneralsetting` untuk mengubahnya.
