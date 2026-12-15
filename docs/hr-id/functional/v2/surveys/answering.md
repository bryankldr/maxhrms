# **Cara Karyawan Menjawab**

Karyawan menjawab dari tautan pribadi yang tidak memerlukan login. Halaman ini menunjukkan apa yang mereka lihat dan menjelaskan survei anonim.

![Halaman survei yang dilihat karyawan](media/employee-answer-page.png)

*Halaman yang dilihat karyawan dari tautan pribadi.*

Tautannya berbentuk `/surveys/s/<token>/`. Tautan ini **tidak memerlukan login**, dan bersifat
pribadi: siapa pun yang memegang tautan dapat menjawab atas nama orang tersebut, sehingga
karyawan sebaiknya tidak meneruskannya.

Di bagian atas, karyawan melihat judul, deskripsi, dan baik catatan hijau
**"Anonim: jawaban Anda tidak dikaitkan dengan Anda"** maupun **"Menjawab sebagai &lt;nama>"**,
serta "Buka sampai ..." bila ada waktu penutupan. Penghitung seperti "0 / 11"
menunjukkan berapa banyak pertanyaan yang sudah dijawab, dengan waktu **Tersimpan** di sampingnya setelah
sesuatu tersimpan. Setiap pertanyaan adalah kartu dengan nomor dan teksnya, tanda
**Wajib** merah jika berlaku, dan tombol jawabannya (untuk skala persetujuan: Sangat tidak setuju hingga Sangat setuju).

- **Jawaban disimpan secara otomatis** sesaat setelah setiap perubahan, dengan pesan "Tersimpan
  14:32" ("Tidak tersimpan - periksa koneksi Anda" jika gagal). Karyawan dapat menutup halaman dan kembali melalui tautan yang sama untuk melanjutkan.
- **Kirim jawaban** memeriksa semuanya. Pertanyaan wajib yang kosong, angka yang bukan angka, atau tanggal yang bukan tanggal ditandai dengan merah, dan
  tidak ada yang dikirim sampai semuanya diperbaiki.
- Setelah mengirim, karyawan melihat tanda centang hijau, judul survei, dan
  "Terima kasih - jawaban Anda telah diterima". Membuka
  tautan tersebut lagi akan muncul "Anda sudah menjawab survei ini".

  ![Halaman terima kasih setelah mengirim](media/thank-you-page.png)

  *Halaman setelah mengirim.*

  ![Halaman sudah dijawab](media/already-answered.png)

  *Tautan yang sama dibuka lagi.*
- Tautan yang salah atau kedaluwarsa menampilkan "Survei tidak ditemukan - tautan salah atau tidak
  lagi berlaku. Minta tautan baru ke HR". Alamat yang mencoba banyak tautan salah
  (30 dalam 10 menit) diblokir selama sisa periode tersebut.

  ![Halaman tautan tidak ditemukan](media/link-not-found.png)

  *Tautan yang salah.*

  ![Halaman survei tidak terbuka](media/survey-not-open.png)

  *Tautan yang digunakan setelah waktu penutupan atau setelah Ditutup.*

## **Survei anonim**

Survei anonim menyimpan jawaban tanpa karyawan tersebut. Beginilah cara kerjanya:

- Selama seseorang masih menjawab, draf mereka terikat pada undangan mereka, sehingga
  mereka dapat kembali ke sana.
- Begitu mereka **mengirim**, ikatan tersebut diputus dalam transaksi yang sama. Sejak saat itu undangan
  berbunyi **Terkirim** dan respons tidak menyebut siapa yang menjawab.
- Oleh karena itu HR selalu dapat melihat **siapa yang telah menjawab** (tab Audiens) tetapi tidak dapat melihat
  **apa yang dijawab setiap orang**. Hasil tidak dapat difilter berdasarkan departemen
  atau karyawan, dan CSV tidak memiliki kolom karyawan.

Survei **non-anonim** tetap menyimpan tautan, sehingga tab Hasil dapat difilter
berdasarkan departemen dan CSV menampilkan nama serta departemen setiap karyawan. Karyawan
diberi tahu jenis surveinya sebelum menjawab.

---
