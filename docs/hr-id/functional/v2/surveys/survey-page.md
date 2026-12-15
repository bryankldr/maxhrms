# **Halaman Suatu Survei**

Setiap survei memiliki halaman sendiri dengan tiga tab: **Pertanyaan**, **Audiens**, dan **Hasil**.

Klik survei untuk membuka halamannya.

![Halaman survei pada tab Pertanyaan](media/survey-page.png)

*Halaman survei, pada tab Pertanyaan.*

Breadcrumb berbunyi Survei › Semua Survei › Detail Survei. Di bagian atas adalah
judul dengan panah **Kembali**, lalu pil status,
audiens, chip **Anonim** jika bersifat anonim, waktu penutupan, dan
deskripsi. Di bawahnya ada tiga tab, masing-masing dengan angka merah di depan namanya: **Pertanyaan**
(berapa banyak pertanyaan), **Audiens** (diundang), dan **Hasil** (terjawab). **Hasil** hanya muncul untuk orang yang
dapat melihat hasil.

Tombol-tombol di kanan atas bergantung pada status survei dan memerlukan izin
untuk mengelolanya (`change_survey` atau menjadi salah satu manajernya):

| Status | Tombol |
|---|---|
| **Draf** | **Edit**, **Simpan ke pustaka**, **Buka dan kirim** |
| **Buka** | **Edit**, **Simpan ke pustaka**, **Ingatkan**, **Tutup** |
| **Ditutup** | **Edit**, **Simpan ke pustaka**, **Buka kembali** |

**Simpan ke pustaka** juga memerlukan `surveys.add_questionnaire`.

## **Tab Pertanyaan**

Setiap pertanyaan adalah baris dengan nomor, teks, lalu tipe dan tanda
"wajib" merah (misalnya "Skala persetujuan · wajib") dan, untuk pertanyaan pilihan,
pilihan-pilihannya. Manajer melihat gagang seret di sebelah kiri,
dan **Edit** serta **Hapus** di sebelah kanan. Seret gagang untuk menyusun ulang; urutan
baru langsung disimpan dan karyawan melihat pertanyaan dalam urutan tersebut.

Klik **Tambah pertanyaan** untuk membuatnya. Formulir memiliki **Simpan** dan **Simpan Dan Tambah Lagi** yang abu-abu.

![Formulir tambah pertanyaan](media/add-question-form.png)

*Formulir Tambah pertanyaan.*

| Kolom | Catatan |
|---|---|
| **Pertanyaan** | Teks yang ditampilkan kepada karyawan. |
| **Tipe** | Lihat tabel di bawah. Pertanyaan baru dimulai sebagai **Pilihan tunggal**. |
| **Wajib** | Saklar, nonaktif secara default. Karyawan tidak dapat mengirim tanpa menjawab. |
| **Pilihan** | Satu pilihan per baris, minimal dua, semuanya berbeda (kotak berbunyi "Satu pilihan per baris, minimal dua"). Hanya digunakan oleh **Pilihan tunggal** dan **Pilihan ganda**; untuk tipe lainnya pilihan diabaikan dan dikosongkan. |

Tipe pertanyaannya:

| Tipe | Yang dilihat karyawan | Dalam hasil |
|---|---|---|
| **Teks singkat** | Kotak satu baris, hingga 500 karakter. | Terdaftar sebagai teks. |
| **Teks panjang** | Kotak yang lebih besar, hingga 4000 karakter. | Terdaftar sebagai teks. |
| **Pilihan tunggal** | Salah satu pilihan Anda. | Diagram donat (batang ketika ada lebih dari enam pilihan). |
| **Pilihan ganda** | Sebanyak apa pun dari pilihan Anda. | Diagram batang. |
| **Rating 1–5** | Tombol 1 hingga 5. | Diagram batang dan rata-rata. |
| **Skala 0–10 (NPS)** | Tombol 0 hingga 10. | Diagram batang, rata-rata, dan skor **NPS**. |
| **Skala persetujuan** | Sangat tidak setuju hingga Sangat setuju (1 hingga 5). | Diagram batang dan rata-rata. |
| **Ya / Tidak** | Dua tombol. | Diagram donat. |
| **Angka** | Kotak angka (desimal diperbolehkan). | Terdaftar, dengan rata-rata, minimum, dan maksimum. |
| **Tanggal** | Pemilih tanggal. | Terdaftar sebagai teks. |

**Menghapus pertanyaan.** Dalam survei **Draf**, pertanyaan selalu dapat dihapus.
Setelah survei dibuka, pertanyaan yang sudah memiliki jawaban tidak dapat
dihapus ("tutup survei saja"). Pertanyaan tanpa jawaban dapat dihapus.

## **Tab Audiens**

![Tab Audiens dengan daftar karyawan yang diundang](media/survey-audience-tab.png)

*Tab Audiens.*

Tiga kartu menampilkan aturan **Audiens** (dan berapa banyak karyawan aktif yang cocok saat ini),
jumlah **Diundang**, dan **Terjawab**. Di bawahnya adalah daftar
undangan:

| Kolom | Keterangan |
|---|---|
| **Karyawan** | Nama dan foto. |
| **Departemen** | Departemen karyawan. |
| **Status** | **Diundang** (abu-abu, belum ada jawaban), **Dimulai** (kuning, beberapa jawaban tersimpan), atau **Terkirim** (hijau). |
| **Diundang** | Kapan undangan dikirim. |
| **Diingatkan** | Kapan pengingat terakhir dikirim. |
| **Terjawab** | Kapan jawaban dikirim. |

Pada survei draf, tab ini menyatakan bahwa undangan dibuat ketika survei
dibuka. Ketika orang belum menjawab, tab ini menampilkan berapa banyak.

Daftar ini juga tempat **keanoniman** terlihat: bahkan pada survei anonim,
HR dapat melihat siapa yang telah menjawab, tetapi tidak apa yang mereka jawab.

## **Tab Hasil**

![Tab Hasil dengan satu grafik per pertanyaan](media/survey-results-tab.png)

*Tab Hasil.*

Memerlukan `surveys.view_surveyresponse`, atau menjadi manajer survei.

Bagian atas menampilkan jumlah **respons** dan **tingkat respons** (misalnya "1 respons · tingkat respons 100%") (undangan
yang dikirim dibagi dengan semua undangan). Hanya respons yang **terkirim**
yang dihitung; draf tidak dihitung. Setiap pertanyaan mendapat kartu sendiri dengan berapa banyak orang
yang menjawabnya:

- Pertanyaan pilihan, Ya / Tidak, Rating, Persetujuan, dan NPS mendapat grafik.
- Pertanyaan **NPS** juga menampilkan skor (promoter dikurangi detractor, sebagai
  persentase), dengan jumlah **promoter** (9 hingga 10), **pasif** (7 hingga 8),
  dan **detractor** (0 hingga 6). Batang NPS berwarna merah, kuning, dan hijau
  sesuai dengan itu.
- Rating, Persetujuan, dan NPS juga menampilkan **Rata-rata**; Angka menampilkan
  rata-rata, minimum, dan maksimum.
- Jawaban teks, angka, dan tanggal didaftarkan.

Jawaban kosong dilewati. Pada survei **non-anonim**, dropdown **departemen**
membatasi hasil ke satu departemen. Pada survei anonim tidak ada
filter semacam itu ("hasil tidak dapat difilter berdasarkan karyawan atau departemen").

**Ekspor CSV** mengunduh respons: satu baris per pengiriman dengan
waktu pengiriman dan satu kolom per pertanyaan, dengan jawaban persetujuan dan Ya / Tidak
ditulis dalam kata-kata. Survei non-anonim juga memiliki kolom **Karyawan** dan
**Departemen**.
