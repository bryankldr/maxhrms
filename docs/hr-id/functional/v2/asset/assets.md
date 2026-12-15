# **Aset**

Daftar aset menampilkan setiap aset, dikelompokkan per kategori. Setiap aset dapat memiliki beberapa unit fisik, dan masing-masing memiliki siklus hidup (Lifecycle) lengkap.

![Daftar aset dikelompokkan per kategori](media/assets-list.png)

*Setiap aset, dikelompokkan per kategori. Klik tombol status untuk memfilter dengan satu klik.*

**Assets → Assets** (halaman berjudul "Asset") mencantumkan setiap aset, dikelompokkan
per **Category** secara bawaan. Di atas daftar ada kotak pencarian, **Filter**,
**Actions**, dan **Create**.

- **Search** dapat dipersempit ke **Name** atau **Category**.
- **Group by** dimulai dari Kategori. **Add level** menambahkan level lain
  (Status, Batch Number), dan **Expand All** serta **Collapse All** membuka
  atau menutup setiap kelompok. Header tiap kelompok menampilkan jumlah aset
  yang dimilikinya dan melakukan pagination sendiri.
- Chip filter di bawah bilah alat menunjukkan apa yang diterapkan. **Save**
  menyimpan filter dan pengelompokan saat ini, dan tanda silang menghapusnya.
- Empat tombol status (**Available**, **In Use**, **Not Available**,
  **Expired**) memfilter dengan satu klik, dan baris membawa warna yang sama:
  kuning, biru, abu-abu, dan merah untuk Expired (tanggal garansi sudah lewat).
- **Select** memilih baris untuk tindakan massal dan menampilkan berapa yang
  dapat dipilih.

Kolomnya adalah Asset Name, Category, Status, Serial No., Batch No, dan
Actions. Tindakan baris adalah **Lifecycle**, **Duplicate**, **Update**, dan
**Delete**. **Actions** berisi **Create Category** (memerlukan
`asset.add_assetcategory`), **Import**, dan **Export**.

Chip filter juga dapat berisi rentang **Expiry date**, yang merupakan yang
ditetapkan oleh kartu Warranty Expiring Soon pada Dashboard saat Anda
mengkliknya. Daftar kemudian hanya menampilkan aset yang garansinya berakhir
dalam jendela tersebut, tetap dikelompokkan per kategori, dan tanda silang
merah menghapus filter.

**Create Category** membuka formulir **Asset Category Creation** dengan
**Name** dan **Description**, keduanya wajib, serta tombol **Save** dan
**Save And Add Another**.

## **Membuat aset**

![Formulir Create Asset](media/asset-create-form.png)

*Membuat aset. Kategori dan batch baru dapat dibuat dari formulir yang sama.*

Pengguna dengan `asset.add_asset` mengklik **Create**. Formulir meminta
**Asset Name**, **Description**, **Serial No.** yang unik, **Purchase Date**
dan **Cost**, **Category** yang wajib, **Batch No** opsional, **Quantity**
(bawaan 1), **Warranty Expiry Date**, dan **Notify Before (days)**. Formulir
berjudul **Asset Creation** dan juga memiliki kolom **Status**.

## **Satu catatan dapat berarti banyak unit fisik**

Aset adalah **model dengan unit**. Menyimpan aset membuat satu **asset item**
ringan per unit, masing-masing dengan nomor seri dan status sendiri
(Available, In Use, Damaged, atau Lost). Dengan kuantitas 1, unit berbagi
nomor seri aset. Dengan kuantitas lebih besar, unit diberi nomor dari nomor
seri dasar: `SN`, `SN-2`, `SN-3`, dan seterusnya.

- Menambah kuantitas menambah unit. **Menurunkan kuantitas tidak pernah
  menghapus**; menghapus unit adalah langkah manual.
- **Status** aset sendiri dihitung dari unitnya: **Available** jika ada unit
  yang tersedia, jika tidak **In Use** jika ada yang dipakai, jika tidak
  **Not Available**. Untuk aset multi-unit, baris juga menampilkan berapa yang
  bebas, misalnya **"Available · 6/10"**. Anda tidak dapat mengubah status
  aset yang sedang dialokasikan.

![Pop-up Asset Items](media/asset-items.png)

*Pop-up Asset Items: ubah nama nomor seri tiap unit dan perbaiki statusnya dalam satu tabel.*

Untuk aset dengan beberapa unit, klik barisnya untuk membuka pop-up detail,
di mana **View Items** (di sebelah **Lifecycle**, **Duplicate**, **Edit**, dan
**Delete**) membuka pop-up **Asset Items** tempat nomor seri setiap unit dapat
diubah namanya dan statusnya diubah (misalnya menjadi **Damaged** atau **Lost**,
atau kembali ke **Available** setelah diperbaiki). Unit yang **In Use**
menampilkan statusnya sebagai teks biasa dan tidak dapat diubah; unit harus
kembali melalui pengembalian terlebih dahulu.

**Duplicate** menyalin aset (atau seluruh kategori) sebagai titik awal untuk
yang baru.

## **Laporan aset**

**Add Report** melampirkan catatan berjudul beserta berkas ke aset, seperti
catatan inspeksi, foto kerusakan, atau lembar servis. Fitur ini tersedia di
dua tempat: bagian bawah formulir **Update** aset (teredup sampai aset
dialokasikan setidaknya sekali), dan pada formulir **Asset Return**, sehingga
siapa pun yang mencatat pengembalian dapat melampirkan laporan kondisi dalam
langkah yang sama. Dari formulir Update, siapa pun yang dapat mengedit aset
dapat menambahkannya; dari tempat lain hanya karyawan yang saat ini memegang
aset atau pengguna dengan `asset.change_asset` yang dapat melakukannya.
Laporan ditampilkan pada pop-up detail aset, dengan tautan ke setiap berkas,
dan sebagai event **Report** dalam lifecycle-nya.

## **Lifecycle**

![Pop-up Asset Lifecycle untuk aset satu unit](media/asset-lifecycle.png)

*Lifecycle aset satu unit.*

**Lifecycle** (juga disebut ledger, memerlukan `asset.view_asset`) dibuka dari
tindakan baris sebagai pop-up berjudul **Asset Lifecycle**, dengan nama aset,
nomor seri, dan kategori di bawah judul. Halaman menampilkan setiap event
dalam kehidupan aset secara berurutan, beserta siapa yang memegangnya dan
statusnya setelah masing-masing:

- **Purchased** dan **Registered**. Registered diberi tanggal saat aset
  ditambahkan ke sistem, bukan saat dibeli.
- **Allocated** dan **Returned**.
- **Movement**: aset dialihkan keluar dari, atau masuk ke, alokasi. Ini
  tampil sebagai **Reassigned Out** ("To &lt;replacement asset>") dan
  **Reassigned In** ("From &lt;original asset>"), dihitung di bawah chip
  Movement.
- **Service**: permintaan servis diajukan (Service Requested), ditangani
  (Service In Progress), atau diberi catatan (Service Note Added), dan ketika
  selesai atau ditolak.
- **Report** dan **Warranty**.

Tata letak halaman:

- Empat tile ringkasan: **Status Now** (aset dengan permintaan servis terbuka
  terbaca **Under Service**), **Held By**, **Times Allocated**, dan **Service
  Requests** dengan jumlah yang masih terbuka, misalnya "1 (1 Open)".
- Tabel memiliki kolom Date, Event, Details, Employee, By, **Held By After**,
  dan **Status After** (In Use, Available, Under Service, Damaged, atau Lost).
  Pengembalian juga menampilkan kondisi yang dicatat saat pengembalian. Baris
  dimuat 20 sekaligus saat Anda menggulir, dengan hitungan seperti "8 Events
  In Total" di bawah tabel.
- **Chip filter** per jenis event dengan hitungan pada masing-masing, rentang
  tanggal Dari / Sampai, dan urutan **Newest First** / terlama dulu.
- Sakelar **Table / Timeline**. Timeline menggambar kisah satu unit, sehingga
  ditawarkan untuk aset satu unit, atau setelah Anda memilih satu unit dari
  dropdown **Unit**. Tampilan **Timeline** menata event sebagai kartu pada
  garis vertikal, terbaru dulu. Setiap kartu menampilkan event, detailnya
  (misalnya catatan servis), karyawan, "By" orang yang melakukannya, tag
  status, dan tanggal. Event terbaru yang sudah terjadi membawa lencana hijau
  **LATEST**, dan event yang masih di masa depan (seperti **Warranty
  Expires**) berada di atas, teredup. Chip filter event disembunyikan dalam
  tampilan ini.
- Event bertanggal di masa depan, seperti garansi yang belum berakhir, teredup
  sebagai yang akan datang.

![Pop-up Asset Lifecycle untuk aset multi-unit](media/asset-lifecycle-units.png)

*Aset multi-unit menambahkan tile unit, kolom Unit, dan dropdown Unit.*

Dengan beberapa unit, deretan tile berwarna menampilkan **Total Units** dan
berapa yang **In Use**, **Available**, **Damaged**, dan **Lost**, dan **Status
Now** juga menampilkan berapa unit yang dipegang ("Available 1/10 Held").
Tabel mendapat kolom **Unit**, dan pembuatan setiap unit tampil sebagai event
**Unit Added** yang dihitung di bawah chip Registered, sehingga aset 10-unit
terbaca "Registered 11".

## **Menghapus**

- **Aset hanya dapat dihapus jika belum pernah dialokasikan.** Jika sedang
  dipakai Anda diberi tahu, dan jika memiliki riwayat alokasi apa pun aset
  dipertahankan, karena riwayat itu harus tetap ada.
- **Kategori hanya dapat dihapus ketika tidak memiliki aset**, dan batch
  hanya ketika tidak ada aset yang menggunakannya.

## **Impor / Ekspor**

- **Import** (memerlukan `asset.add_asset`) memuat aset dari spreadsheet.
  Unduh templatenya terlebih dahulu. Kolomnya adalah Asset name, Description,
  Serial No., Purchase date, Purchase cost, Category, Status, dan Batch
  number. Kategori dan batch yang belum ada dibuat. Baris yang gagal
  dikembalikan dalam file dengan kolom Error yang menyebutkan apa yang salah
  (misalnya nomor seri duplikat).
- **Export** menulis kolom yang sama ke file Excel, untuk baris yang dipilih
  atau untuk himpunan terfilter. Memerlukan akses ekspor.

## **Otomatisasi**

Dua tugas terjadwal harian menjaga penanganan kedaluwarsa tetap otomatis:

- **Notifikasi kedaluwarsa**: sekali sehari, aset yang tanggal garansi berakhir
  dikurangi **Notify Before (days)**-nya jatuh pada hari ini mendapat
  notifikasi yang dikirim ke pemiliknya, atau ke superuser jika tidak ada
  pemilik.
- **Auto-expire**: sekali sehari, aset yang tanggal berakhirnya sudah lewat
  dipindahkan ke **Not Available**. **Aset kedaluwarsa tidak dapat
  dialokasikan**; hanya aset yang Available dan tidak memiliki tanggal
  berakhir atau tanggalnya di masa depan yang dapat dipilih.
