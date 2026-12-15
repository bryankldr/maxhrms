# **Survei**

**Survei** adalah daftar semua survei. Dari sini Anda dapat mencari, memfilter, membuat, mengedit, dan menghapus survei.

**Survei → Survei** (memerlukan `surveys.view_survey`) adalah daftar semua survei.
Halaman ini berjudul **Survei** (breadcrumb-nya berbunyi Survei › Semua Survei). Halaman
membuka dalam tampilan daftar; dua tombol di samping kotak pencarian mengalihkan antara
tampilan **daftar** dan **kartu**, dan **Filter** serta **Buat** berada di sampingnya.

![Daftar survei dengan kolom status, audiens, dan terjawab](media/surveys-list.png)

*Daftar Survei.*

| Kolom | Keterangan |
|---|---|
| **Judul** | Judul survei. |
| **Status** | Pil berwarna: **Draf** (abu-abu), **Buka** (biru), atau **Ditutup** (merah). |
| **Audiens** | "Semua karyawan", nama departemen atau jabatan, atau "N karyawan" untuk daftar yang dipilih secara manual (ditulis "1 employees" meskipun hanya satu). |
| **Diundang** | Jumlah undangan yang ada. Angka ini 0 sampai survei pertama kali dibuka. |
| **Terjawab** | "terjawab / diundang (tarif %)", atau tanda pisah jika belum ada yang diundang. |
| **Ditutup pada** | Tanggal penutupan, atau tanda pisah. |

Setiap baris memiliki garis warna di sebelah kirinya yang sesuai dengan statusnya, serta kotak
dicentang; mencentang baris menampilkan tombol **Pilih (n)** di atas daftar (dibaca dari kode produk; kami tidak menjalankannya). Judul kolom **Tindakan**
memiliki tombol pengaturan kecil untuk kolom-kolom.

Klik baris mana pun untuk membuka halaman survei tersebut. Tombol barisnya adalah **Buka**, **Edit**
(`change_survey`), dan **Hapus** (`delete_survey`). Tombol **Buka / Draf / Ditutup**
di bawah daftar memfilter survei berdasarkan status saat diklik.

![Survei dalam tampilan kartu](media/surveys-card-view.png)

*Tampilan kartu.*

Tampilan kartu menampilkan satu kartu per survei, dengan garis warna untuk statusnya
dan baris **Audiens**, **Terjawab**, serta **Ditutup pada**. Setiap kartu memiliki menu
**⋮** dengan **Buka**, **Edit**, dan **Hapus** yang sama, dan mengklik kartu membuka
survei tersebut.

**Pencarian dan filter.** Kotak pencarian mencari berdasarkan judul. **Filter** membuka panel
**Filter Survei** di sebelah kanan dengan kotak **Cari filter**, lalu **Status**,
**Audiens**, **Anonim** (dropdown yang berbunyi "Unknown" sampai Anda memilih),
**Ditutup mulai** dan **Ditutup sampai**, serta bagian **Grupkan Berdasarkan** yang dapat dilipat yang
mengelompokkan daftar berdasarkan Status, Audiens, atau Dibuat oleh. **Hapus semua** dan **Terapkan** berada
di bagian bawah. Daftar juga dapat diurutkan berdasarkan Judul, Status, dan Ditutup pada (panah
pada judul kolom).

![Panel Filter Survei](media/surveys-filter-panel.png)

*Panel filter.*

## **Membuat survei**

Klik **Buat** (memerlukan `surveys.add_survey`).

![Formulir buat survei](media/create-survey-form.png)

*Formulir Buat survei.*

| Kolom | Catatan |
|---|---|
| **Mulai dari** | **Survei kosong**, atau kuesioner dari Pustaka, yang menyalin pertanyaannya ke dalam survei baru. Kolom ini hanya muncul ketika pustaka memiliki setidaknya satu kuesioner, dan hanya saat membuat. |
| **Judul** | Wajib, maksimal 150 karakter. |
| **Deskripsi** | Opsional. Karyawan melihatnya di atas pertanyaan dan dalam e-mail. |
| **Anonim** | Aktif secara default. Lihat [Survei anonim](/hr-id/functional/v2/surveys/answering#anonymous-surveys). |
| **Audiens** | **Semua karyawan**, **Departemen**, **Jabatan**, atau **Karyawan terpilih**. |
| **Departemen / Jabatan / Karyawan** | Hanya kolom untuk audiens yang dipilih yang ditampilkan, dan Anda harus memilih setidaknya satu. Apa pun yang tersisa di dua kolom lainnya akan dibuang saat disimpan. |
| **Manajer** | Karyawan yang dapat melihat hasil dan mengirim pengingat tanpa izin modul. |
| **Buka pada / Tutup pada** | Tanggal dan waktu opsional. Waktu penutupan harus setelah waktu pembukaan. |

**Mulai dari**, **Anonim**, dan **Manajer** masing-masing memiliki ikon **i** kecil yang
menampilkan teks bantuan. **Anonim** adalah saklar, ditampilkan di samping **Audiens**, dan
**Buka pada / Tutup pada** adalah pemilih tanggal dan waktu. Formulir memiliki tombol **Simpan**
dan tombol **Simpan Dan Tambah Lagi**; tombol kedua tampak abu-abu dalam
tangkapan layar, dan setelah **Simpan**, halaman survei baru terbuka.

Setelah disimpan, Anda tiba di halaman survei baru tersebut. Pesannya berbunyi "Survei
dibuat - sekarang tambahkan pertanyaannya", atau, jika dimulai dari pustaka, "periksa
pertanyaannya".

**Edit** membuka formulir yang sama tanpa kolom **Mulai dari** dan hanya dengan tombol
**Simpan**, serta memerlukan `surveys.change_survey`. Memilih **Karyawan terpilih**
menampilkan kolom **Karyawan** (dengan orang yang dipilih sebagai tag merah)
di antara **Audiens** dan **Manajer**.
