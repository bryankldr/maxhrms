# **Keterlambatan & Kepulangan Awal**

Halaman ini mencantumkan kedatangan terlambat dan kepulangan awal yang ditandai oleh MAX HRMS, dan tempat manajer dapat menambahkan penalti.

![Daftar Keterlambatan & Kepulangan Awal](media/late-early.png)

*Setiap kedatangan terlambat atau kepulangan awal yang ditandai.*

**Attendance → Late Arrival & Early Departure** mencantumkan tanda yang dibuat otomatis saat check-in dan check-out. Ini adalah satu daftar (tanpa tab). Kolomnya adalah **Employee**, **Type** (Late Arrival atau Early Departure), **Attendance Date**, **Check-In**, **Check-Out**, dan dari pemilih kolom, **In Date**, **Out Date**, **Min Hour**, **At Work**, dan **Penalties** (hitungan yang menautkan ke penalti). Filter mencakup saklar **Validated?** dan **OT Approved?**. Mengklik baris membuka pop-up **Details**.

Entri sidebar disembunyikan ketika **Track Late Arrival & Early Departure** nonaktif, dan tidak ada tanda baru yang dibuat. Catatan yang sudah ada tetap ada. Alamat halaman itu sendiri tetap terbuka meski demikian.

## **Penalti**

Tidak ada penalti otomatis. Orang yang memutuskan.

![Formulir penalti](media/penalty-form.png)

*Menambahkan penalti untuk catatan terlambat atau awal.*

Tombol kuning **Penalty** pada baris membuka formulir dengan **Leave type** (hanya jenis yang memiliki saldo bagi karyawan), **Deduct Leaves** (dibulatkan ke setengah hari), **Deduct from Carry Forward** (ambil dari hari bawaan terlebih dahulu), dan **Penalty Amount** (denda yang memengaruhi slip gaji). Tabel menampilkan hari yang tersedia dan hari bawaan karyawan. Menyimpan menampilkan "Penalty/Fine added". Jenis cuti opsional ketika hari yang dikurangi bernilai 0. Lebih dari satu penalti dapat ditambahkan ke catatan yang sama. Hari yang dikurangi dikeluarkan dari saldo karyawan di modul Leave, dan menghapus catatan terlambat atau awal juga menghapus penalti yang tertaut padanya. Tombol **Remove** hanya menghapus catatan terlambat atau awal (konfirmasinya menyebut "attendance", tetapi kehadirannya tidak dihapus).

## **Melihat penalti Anda sendiri (tampilan karyawan)**

![Tab Penalty Account pada profil](media/penalty-account-tab.png)

*Tab Penalty Account milik karyawan sendiri, dengan penalti yang ditambahkan padanya.*

Karyawan tidak perlu menunggu HR untuk mengetahui apa yang dikurangi. Setiap karyawan dapat melihat penalti mereka di bawah **My Profile → Penalty Account** (buka profil dari menu pengguna di kanan atas). Tab yang sama ada di profil setiap karyawan untuk HR dan manajer.

Setiap penalti adalah satu baris:

- **Leave Type**: jenis cuti tempat hari diambil.
- **Minus Days**: berapa hari yang dikurangi.
- **Deducted From CFD**: Ya jika diambil dari hari bawaan, Tidak jika tidak.
- **Penalty amount**: denda yang memengaruhi slip gaji (0.0 ketika hanya cuti yang dikurangi).
- **Date**: tanggal catatan terlambat atau awal.
- **Penalty Type**: "Late come or Early out".
- **Applied For**: catatan mana yang dimaksud, misalnya "Late Arrival" beserta tanggalnya.

Saldo cuti yang sesuai ada di bawah **Leave**. Jika tab kosong, tidak ada yang dikurangi. Penalti ditambahkan oleh manajer dari **Late Arrival & Early Departure** (lihat [Penalti](#penalti)), dan lencana **Penalties** pada catatan terlambat atau awal (dan pada **My Attendances**) menunjukkan jumlahnya.

::: info Tombol Delete
Tab menampilkan tombol merah **Delete** pada setiap baris, termasuk untuk karyawan. Menghapus memerlukan izin `base.delete_penaltyaccounts`, sehingga tanpa izin itu klik mengarah ke halaman tanpa izin alih-alih menghapus penalti. Ketika penalti dihapus, hari yang dikurangi kembali ke saldo cuti (ke hari bawaan jika diambil dari sana), dan pengurangan slip gaji yang sesuai dihapus.
:::
