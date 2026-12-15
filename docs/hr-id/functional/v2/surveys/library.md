# **Pustaka**

**Pustaka** menyimpan kuesioner yang ingin Anda gunakan kembali, sehingga survei baru tidak perlu dimulai dari halaman kosong.

**Survei → Pustaka** (memerlukan `surveys.view_survey`) menyimpan kuesioner yang
ingin Anda gunakan kembali. Halaman ini membuka dalam tampilan kartu, dengan tampilan daftar di sampingnya.

![Pustaka dengan satu kartu per kuesioner](media/library-cards.png)

*Pustaka.*

Satu baris pendek di bawah judul menjelaskan halaman ini: kuesioner siap pakai; survei yang dimulai darinya mendapatkan salinan pertanyaannya, yang dapat Anda ubah sebelum
membuka; dan untuk menyimpan kuesioner Anda sendiri di sini, gunakan **Simpan ke pustaka** pada
halaman survei. Tombol **Tindakan** berisi **Muat kuesioner standar**.

Kartu atau baris menampilkan **Judul**, jumlah **Pertanyaan**, dan apakah bersifat
**Anonim** atau **Tidak anonim**; setiap kartu memiliki menu **⋮** dengan **Gunakan**,
**Edit**, dan **Hapus**. Klik kartu untuk membuka pop-up detailnya dengan deskripsi dan
daftar lengkap pertanyaan beserta tipenya. Pop-up berjudul **Kuesioner**,
menampilkan judul dan jumlah pertanyaan, lalu **Deskripsi**, **Anonim** atau **Tidak
anonim**, dan pertanyaan bernomor (misalnya "Rating 1–5 · wajib"),
dengan panah **sebelumnya / berikutnya** merah di bagian atas untuk berpindah antar kuesioner.

![Pop-up detail kuesioner](media/questionnaire-detail.png)

*Pop-up detail kuesioner.*

Tombolnya adalah:

- **Gunakan** (memerlukan `add_survey`): membuka formulir Buat survei yang sudah terisi
  dengan judul, deskripsi, dan keanoniman kuesioner. Menyimpan menyalin
  pertanyaannya ke survei baru, di mana mereka dapat diubah dengan bebas. Mengubah survei
  tidak pernah mengubah salinan di pustaka.
- **Edit** (`change_questionnaire`): hanya mengubah **Judul**,
  **Deskripsi**, dan pengaturan **Anonim**. Pertanyaannya tidak diedit di sini.
- **Hapus** (`delete_questionnaire`). Survei yang sudah dibuat darinya tidak
  terpengaruh.

Tidak ada tombol **Buat**. Kuesioner dibuat dari survei yang sudah ada:

![Formulir simpan ke pustaka](media/save-to-library-form.png)

*Simpan ke pustaka, dari halaman survei.*

Pada halaman survei, **Simpan ke pustaka** (memerlukan `add_questionnaire`) membuka formulir
dengan judul, deskripsi, dan keanoniman survei, serta tombol **Simpan Dan Tambah Lagi**
dan **Simpan** (yang pertama tampak abu-abu). **Simpan sebagai** memilih **Kuesioner baru**,
atau **Ganti: &lt;judul>** untuk menggantikan pertanyaan kuesioner yang ada
menggunakan pertanyaan survei ini. Survei harus memiliki setidaknya satu pertanyaan.

Ini juga berarti cara mengubah pertanyaan kuesioner adalah mengeditnya di
suatu survei lalu **Mengganti** kuesioner tersebut.

## **Kuesioner standar**

Di bawah **Tindakan**, **Muat kuesioner standar** (memerlukan `add_questionnaire`)
menambahkan tiga kuesioner siap pakai:

- **Employee Net Promoter Score (eNPS)**: anonim. Satu pertanyaan rekomendasi
  0 hingga 10 dan dua pertanyaan terbuka.
- **Employee engagement pulse**: anonim. Sepuluh pernyataan persetujuan wajib
  (kejelasan, perangkat, umpan balik, pengakuan, pertumbuhan, suara, tujuan, beban kerja, tim,
  niat bertahan) dan satu pertanyaan terbuka.
- **New hire check-in: the first 30 days**: **tidak** anonim, sehingga HR dapat menindaklanjuti.
  Rating 1 hingga 5, enam pernyataan persetujuan, pertanyaan Ya / Tidak tentang
  informasi perusahaan, dan dua pertanyaan terbuka.

Memuat ulang tidak menambahkan apa pun yang sudah ada, dan kuesioner standar
yang Anda ubah dibiarkan sesuai perubahan Anda. Kuesioner yang Anda hapus akan kembali.
Hal yang sama dapat dilakukan dari baris perintah dengan `manage.py seed_survey_library`.

---
