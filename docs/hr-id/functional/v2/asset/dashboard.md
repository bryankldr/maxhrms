# **Dasbor Aset**

**Asset Dashboard** meringkas inventaris aset: berapa banyak aset, dalam keadaan apa, apa yang menunggu persetujuan, dan apa yang akan kedaluwarsa.

![Dasbor Aset](media/asset-dashboard.png)

*Dasbor Aset lengkap.*

**Assets → Dashboard**, terlihat oleh siapa pun yang memiliki `asset.view_assetcategory`.
Di atas ada tombol periode (**Today**, **This Week**, **Last Week**, **This
Month**, **Last Month**, **This Year**), pemilih tanggal Dari / Sampai, tombol
**Customize**, dan indikator refresh dengan sakelar refresh otomatis.
**Customize** membuka panel untuk memilih kartu grafik mana yang ditampilkan;
pilihan disimpan hanya di browser Anda.

Sebagian besar halaman ini adalah **cuplikan keadaan saat ini**, dan hanya dua
hal yang mengikuti pemilih tanggal, sehingga mudah salah membaca satu sebagai
yang lain:

- **Mengikuti pemilih:** **Pending Requests** (permintaan yang diajukan dalam
  rentang yang masih menunggu persetujuan) dan **Recent Allocations** (aset
  yang dialokasikan dalam rentang).
- **Tidak pernah mengikuti pemilih:** sisanya, yaitu **Total Assets**,
  **Service Requests**, **Warranty Expiring Soon**, dan setiap grafik.

## **Kartu KPI**

- **Total Assets**: ukuran seluruh inventaris, dengan chip untuk setiap
  status (misalnya "188 In Use", "7 Available", "0 Not Available").
- **Pending Requests**: permintaan aset berstatus **Requested** yang diajukan
  dalam periode terpilih ("Awaiting Approval").
- **Service Requests**: setiap permintaan servis yang masih berstatus
  **Requested**, apa pun periodenya.
- **Warranty Expiring Soon**: aset yang garansinya berakhir dalam 30 hari
  ke depan. Mengkliknya membuka daftar Aset dengan filter **Expiry date**
  yang sudah diterapkan untuk jendela 30 hari tersebut, misalnya "30 Nov 2026 –
  30 Dec 2026".

## **Grafik dan panel**

- **Asset Status**: donat semua aset menurut status (In Use, Available, Not
  Available), dengan total di tengah.
- **Request Status**: donat **semua** permintaan aset menurut status
  (Requested, Approved, Rejected).
- **Assets by Category**: batang yang menunjukkan bagian aset yang sedang
  dipakai, tersedia, dan tidak tersedia di setiap kategori.
- **Value by Category**: total biaya pembelian per kategori, untuk semua aset
  (bukan hanya yang dibeli dalam rentang pemilih).
- **Assets by Department**: aset yang saat ini dipegang, per departemen
  pemegangnya. Hanya menghitung pemegang yang merupakan karyawan aktif.
- **Asset Age**: armada menurut kelompok umur (di bawah 1 tahun, 1–2, 2–3, 3–5,
  dan 5+ tahun).
- **Expiring Soon**: aset di balik kartu garansi, yang paling cepat berakhir
  dulu, dalam jendela tetap 30 hari.
- **Recent Allocations**: aset yang dialokasikan dalam periode terpilih,
  dengan rentang tanggal ditampilkan di bawah judul.
