# **Permintaan & Alokasi**

Halaman ini menampung seluruh siklus permintaan, alokasi, servis, dan pengembalian: aset Anda sendiri, permintaan aset, permintaan servis, dan alokasi.

**Assets → Requests & Allocation** memiliki hingga empat tab, masing-masing
dengan lencana hitungan, kotak pencarian, dan **Filter**. Sisa bilah alat
berbeda per tab, dan setiap daftar memiliki tombol **Select**. Karyawan biasa
melihat tiga tab pertama; **Asset Allocation** memerlukan
`asset.view_assetassignment`.

## **Aset Saya**

![Tab Aset Saya](media/my-assets-tab.png)

*Aset Anda sendiri. Dari sini Anda melaporkan masalah dengan Request Service.*

Aset yang saat ini atau sebelumnya dialokasikan kepada Anda, beserta
kategorinya (tanggal garansi dan status ada di tab Asset pada profil karyawan).
Tab ini hanya memiliki pencarian dan Filter. Kolom **Actions** setiap baris
berisi tombol **Request Service** (lihat [Permintaan servis](/hr-id/functional/v2/asset/requests-allocation#service-requests)), dan
karyawan yang memegang aset juga dapat mengklik untuk meminta aset
dikembalikan, yang memberitahu semua orang dengan `asset.change_assetassignment`.

## **Asset Request**

![Tab Asset Request](media/asset-request-tab.png)

*Setiap permintaan, dengan tindakan Approve dan Reject cepat di baris.*

Kolomnya adalah Request User, Asset Category, Requested Date, Status, dan
Actions. Anda melihat permintaan Anda sendiri, dan permintaan jalur pelaporan
Anda jika Anda mengelola orang. **Create** mengajukan permintaan.

![Formulir Asset Request](media/asset-request-form.png)

*Meminta aset: berdasarkan kategori, bukan unit tertentu.*

Formulir memiliki **Requesting User** (terisi dengan diri Anda), **Asset
Category** (keduanya wajib), dan **Description** opsional, dengan **Save**
dan **Save And Add Another**. Pengguna dengan `asset.add_assetrequest` dapat
mengubah requesting user untuk mengajukan permintaan atas nama orang lain.
Permintaan dimulai sebagai **Requested**. Penyetuju (siapa pun dengan
`asset.add_assetassignment`) kemudian dapat:

- **Approve** permintaan. Ini membuka formulir alokasi untuk karyawan
  tersebut, dibatasi pada aset yang tersedia di kategori yang diminta (dan,
  untuk aset multi-unit, unit yang diserahkan). Hanya saat formulir itu
  disimpan permintaan menjadi **Approved**, dan karyawan diberitahu.
- **Reject** permintaan. Permintaan menjadi **Rejected** dan karyawan
  diberitahu. Setelah permintaan Approved atau Rejected, tombolnya teredup.

## **Service Request**

![Tab Service Request](media/service-request-tab.png)

*Permintaan servis, berstrip warna per status, dengan status yang dapat diubah di baris.*

Permintaan servis, dicakup seperti permintaan aset. Tombol status memfilter
menurut status, setiap baris memiliki strip warna yang cocok, dan kolom
**Status** adalah dropdown sehingga dapat diubah di tempat. Tombol baris adalah
**History**, **Add Note**, dan **Return**, dan dua terakhir hanya ditampilkan
untuk pengguna dengan `asset.change_assetassignment`. **Add Note** membuka
pop-up kecil **Add Note** dengan kotak teks ("Add a note...") dan tombol
**Save**. Catatan ditambahkan ke log catatan permintaan, dan ke lifecycle
aset sebagai event **Service Note Added**.

## **Asset Allocation**

![Tab Asset Allocation](media/asset-allocation-tab.png)

*Setiap alokasi, aktif atau sudah dikembalikan.*

Setiap alokasi, dengan **Actions** (yang berisi **Asset Renewal**) dan
**Create** untuk mengalokasikan langsung. Kolomnya adalah Allocated User,
Asset, Asset Item, Assigned Date, Return Date, Return Status, Options, dan
Actions. Untuk aset yang masih keluar, Return Date terbaca "Allocated",
Return Status terbaca "None", dan kolom Actions memiliki tombol merah
**Return**. Untuk yang sudah dikembalikan, tampil tanggal dan status nyata,
kolom Actions terbaca "Returned", dan opsi **Edit** teredup.

Mengklik baris membuka pop-up **Details** dengan departemen dan jabatan
karyawan, siapa yang menyerahkan aset, tanggalnya, aset dan itemnya, status
permintaan servis terbarunya, deskripsi pengembalian, dan tombol **Return**.

### **Mengalokasikan aset**

![Formulir Asset Allocation](media/asset-allocation-form.png)

*Mengalokasikan aset langsung, tanpa permintaan.*

Alokasi dibuat baik dengan menyetujui permintaan, atau langsung dengan
**Create** pada tab ini. Formulir memiliki **Asset**, **Assigned To**,
**Assigned By** (terisi dengan Anda), dan **Assign Condition Images**, semua
wajib. Jika hanya satu unit yang bebas, unit itu dipilih untuk Anda; jika
beberapa, kolom **Asset Item** muncul dan Anda harus memilih. Kedua jalur
mengubah unit tersebut menjadi **In Use**, dan ketika semua unit aset sudah
keluar, aset itu sendiri menjadi **In Use**.

- Formulir hanya mencantumkan aset yang **Available dan tidak kedaluwarsa**.
- Formulir terbuka bagi pengguna yang dapat melihat tab Asset Allocation,
  tetapi menyimpannya memerlukan `asset.add_asset`, jadi berikan kedua izin
  kepada siapa pun yang menyerahkan aset.
- Alokasi langsung tidak mengirim **notifikasi** apa pun kepada karyawan;
  menyetujui permintaan mengirimkannya.

### **Mengembalikan aset**

![Formulir Asset Return](media/asset-return-form.png)

*Menyelesaikan pengembalian, dengan bukti foto kondisi.*

Pengguna dengan `asset.change_assetassignment` mengklik **Return** pada
alokasi. Formulir **Asset Return** meminta **Return Status**, **Return Date**
(hari ini secara bawaan, tidak di masa depan), catatan **Return Condition**,
dan **Return Condition Images**. Foto wajib kecuali statusnya **Lost**.
Status menentukan apa yang terjadi selanjutnya:

| Return status | Efek |
|---|---|
| **Healthy** | Unit kembali ke **Available**, dan status aset dihitung ulang. |
| **Minor damage** atau **Major damage** | Pengembalian dicatat dan **Quantity** aset yang dapat dipakai berkurang satu (untuk aset satu unit aset menjadi **Not Available** sebagai gantinya). Unit yang dikembalikan itu sendiri **tidak** dilabeli ulang Damaged dan tidak dibebaskan, jadi perbaiki secara manual setelahnya jika perlu. |
| **Lost** | Unit ditandai **Lost**, dan kuantitas aset berkurang dengan cara yang sama. |

Ketika aset dikembalikan, setiap permintaan servis terbuka untuk alokasi itu
ditutup sebagai **Returned**. Jika **Asset Fine** aktif (lihat
[Aturan Aset](/hr-id/functional/v2/asset/rule)) dan modul Payroll terpasang, formulir
juga menampilkan tombol **Add Fine** untuk membebankan karyawan.

## **Permintaan servis**

![Formulir Service Request](media/service-request-form.png)

*Mengajukan permintaan servis dari My Assets.*

Karyawan yang memegang aset mengajukan **Service Request** dari **My
Assets**: pop-up berjudul dengan nama aset dan meminta satu **Description**
wajib tentang masalahnya. Pengguna dengan `asset.change_assetassignment`
juga dapat mengajukan satu untuk setiap alokasi aktif dengan memilihnya dari
daftar. Perlu diketahui:

- Semua orang dengan `asset.change_assetassignment` diberitahu ketika satu
diajukan.
- Setiap alokasi hanya dapat memiliki **satu permintaan terbuka** (Requested
  atau In Progress) pada satu waktu, dan permintaan hanya dapat diajukan
  terhadap alokasi yang masih aktif.
- Statusnya adalah **Requested**, **In Progress**, **Completed**, **Rejected**,
  dan **Returned**.
- Mengatur permintaan menjadi **Completed** atau **Rejected** mencatat siapa
  yang menyelesaikannya dan kapan, dan memberitahu karyawan. Status lainnya
  tidak mengirim notifikasi.

![Pop-up detail Service Request](media/service-request-detail.png)

*Pop-up detail: stepper status, masalah, log catatan, dan riwayat.*

Mengklik permintaan membuka pop-up detailnya: status sebagai stepper, lalu
aset, tanggal permintaan, deskripsi masalah, dan **catatan**. Pengguna dengan
`asset.change_assetassignment` menggerakkan status dan menambah catatan;
catatan menumpuk sebagai log yang menunjukkan siapa menulis masing-masing.
**History** mencantumkan setiap permintaan lain yang diajukan pada alokasi
yang sama.

## **Pada profil karyawan**

![Tab Asset pada profil karyawan](media/profile-asset-tab.png)

*Tab Asset pada profil karyawan.*

Profil karyawan memiliki tab **Asset**, terlihat oleh karyawan itu sendiri,
manajer pelapornya, dan siapa pun dengan `asset.view_asset`. Tab ini
menampilkan alokasi dan permintaan aset karyawan. Karyawan, dan pengguna
dengan `asset.add_assetrequest`, dapat mengajukan permintaan dari tab ini.
