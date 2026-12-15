# **Membuka, Mengingatkan, dan Menutup**

Tombol-tombol di bagian atas halaman survei memindahkan survei di antara status **Draf**, **Buka**, dan **Ditutup** serta mengirim undangan.

**Buka dan kirim** (atau **Buka kembali**) meminta konfirmasi:

![Konfirmasi buka dan kirim](media/open-confirmation.png)

*Konfirmasi sebelum survei dibuka.*

dan kemudian:

1. Menolak jika survei belum memiliki pertanyaan ("Tambahkan setidaknya satu pertanyaan sebelum
   membuka survei").
2. Mengatur status menjadi **Buka**.
3. Membuat **undangan** untuk setiap karyawan aktif dalam audiens yang
   belum memilikinya.
4. Untuk setiap undangan baru, mengirim **notifikasi MAX HRMS** ("Anda diundang
   ke survei ...") yang membuka tautan pribadi, dan **e-mail** dengan
   tautan tersebut. E-mail memerlukan server e-mail yang terkonfigurasi; tanpa itu pesan
   "Belum ada server e-mail yang diatur - karyawan hanya diberitahu melalui MAX HRMS" akan
   ditampilkan. Karyawan tanpa akun pengguna tidak mendapat notifikasi, dan yang
   tanpa alamat e-mail tidak mendapat e-mail.

Subjek e-mail adalah judul survei, dan pengirimnya berasal dari nama pengirim yang
terkonfigurasi di server e-mail. Isi e-mail menyapa karyawan ("Halo, Emily
Clark!"), menyatakan "Anda diundang ke survei singkat" dengan judul dan
deskripsi, serta memiliki tombol merah **Ikuti survei** yang memuat tautan pribadi.
Di bawahnya, teks kecil menyatakan apakah survei bersifat anonim, bahwa jawaban disimpan
seiring proses, dan kapan survei dibuka sampai. **Ingatkan** mengirim e-mail yang sama
dengan "Pengingat:" di depan subjek dan "Survei masih menunggu
jawaban Anda" di isi. Karyawan menjawab dari tombol tersebut.

Undangan ditandai sebagai terkirim meskipun notifikasi maupun
e-mail sebenarnya tidak dapat terkirim.

![Konfirmasi ingatkan](media/remind-confirmation.png)

*Konfirmasi Ingatkan.*

**Ingatkan** menanyakan "Ingatkan semua orang yang belum menjawab?" dengan **Konfirmasi** dan
**Batal** dan, hanya selama survei masih menerima
jawaban, mengirim notifikasi dan e-mail pengingat kepada semua yang belum
mengirim, serta mencatat waktu **Diingatkan** mereka.

![Konfirmasi tutup](media/close-confirmation.png)

*Konfirmasi Tutup.*

**Tutup** menanyakan "Tutup survei? Tidak ada lagi jawaban yang akan diterima." dengan
**Konfirmasi** dan **Batal**, serta mengatur status menjadi **Ditutup**; tautan pribadi
kemudian menampilkan "Survei ini sedang tidak terbuka".

**Buka kembali** pada survei yang ditutup membukanya lagi dan membuat undangan untuk
orang yang bergabung dengan audiens sejak itu. Ini tidak mengingatkan mereka yang sudah diundang;
gunakan **Ingatkan** untuk itu.

**Buka pada dan Tutup pada** diperiksa ketika seseorang menggunakan tautan:

- Sebelum **Buka pada**, atau setelah **Tutup pada**, tautan menampilkan "Survei ini
  sedang tidak terbuka", meskipun statusnya masih berbunyi **Buka**.
- Tidak ada yang mengubah status secara otomatis. Survei yang waktu penutupannya telah lewat
  tetap **Buka** di daftar sampai manajer mengklik **Tutup**, dan **Ingatkan**
  kemudian ditolak ("Survei tidak terbuka").
- Undangan dikirim ketika Anda mengklik **Buka dan kirim**, meskipun **Buka pada** berada
  di masa depan.

---
