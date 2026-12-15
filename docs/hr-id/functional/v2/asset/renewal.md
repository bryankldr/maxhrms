# **Perpanjangan Aset**

Perpanjangan Aset mencantumkan aset yang dialokasikan yang garansinya akan berakhir atau sudah berakhir, dan memungkinkan Anda memindahkan alokasi ke aset pengganti.

![Halaman Perpanjangan Aset](media/asset-renewal.png)

*Alokasi aktif yang bergantung pada aset yang akan kedaluwarsa, atau sudah kedaluwarsa.*

**Asset Renewal** dibuka dari **Actions → Asset Renewal** pada tab **Asset
Allocation** dan memerlukan `asset.change_assetassignment`. Halaman mencantumkan
setiap alokasi aktif yang garansi asetnya berakhir dalam 30 hari ke depan atau
sudah berakhir, yang paling cepat dulu, dengan pencarian dan filter sendiri.
Halaman ini adalah tampilan "apa yang perlu saya tangani sebelum kedaluwarsa",
bukan laporan kedaluwarsa umum (itu adalah panel Expiring Soon pada Dashboard).
Halaman berjudul **Asset Renewal** dan memiliki kotak pencarian, **Filter**,
dan tombol **Select**. Kolomnya adalah Employee, Asset, Category, Warranty
Expiry Date, **Days Left**, dan Actions. **Days Left** terbaca "27 days left"
untuk aset yang masih dalam garansi dan "Expired 18 days ago" berwarna merah
setelah tanggalnya lewat. Setiap baris memiliki tombol merah **Reassign** di
kolom Actions.

![Formulir Reassign Asset](media/asset-reassign-form.png)

*Reassign: menukar alokasi ke pengganti dari kategori yang sama.*

**Reassign** pada baris membuka pop-up **Reassign Asset**. Pop-up menampilkan
**Employee** dan **Current Asset** sebagai teks hanya-baca, lalu dropdown
**Replacement Asset** dan tombol **Reassign**. Hanya aset yang Available,
tidak kedaluwarsa, dan berada di kategori yang sama yang ditawarkan. Alokasi
kemudian menunjuk ke pengganti, perpindahan dicatat dalam lifecycle kedua
aset sebagai event **Reassigned Out** pada aset lama dan event **Reassigned
In** pada pengganti, dan aset lama kembali ke Available (kecuali sudah
kedaluwarsa). Jika pengganti kini dialokasikan penuh, pengganti menjadi In
Use.

Alokasi itu sendiri berpindah, bersama dengan permintaan servis yang
diajukan padanya. Setelah itu lifecycle pengganti menampilkan karyawan
sebagai pemegang (**Held By**, **Times Allocated**, **Service Requests**) dan
membawa event servis, sementara lifecycle aset lama hanya menampilkan event
**Reassigned Out**-nya, **Held By** terbaca "—", dan **Times Allocated**-nya
turun menjadi 0. Perlu diketahui: ini mengubah *aset* mana yang ditunjuk
alokasi tetapi tidak mengubah unit spesifik yang dipakai alokasi lama, jadi
lakukan pengembalian pada alokasi lama jika unit tersebut perlu dirapikan.
