# **Pertanyaan yang Sering Diajukan**

Jawaban singkat untuk pertanyaan yang sering muncul di modul Kinerja.

## **Mengapa tile Objectives dan grafik Objective Status menampilkan angka berbeda?**
Tile menghitung setiap penugasan terbuka, berapa pun tanggalnya. Grafik hanya menghitung pekerjaan yang tumpang tindih dengan periode yang Anda pilih. Samakan periodenya, atau bandingkan keduanya untuk "This Year".

## **Mengapa bonus points saya tidak muncul?**
Hanya aturan yang diset ke **Objective, Owner, Closing** yang memberikan poin secara otomatis, dan hanya ketika objective ditutup pada atau sebelum tanggal akhirnya. Aturan untuk members, managers, key results, atau "Completing" tidak bekerja. Berikan poin tersebut secara manual di bawah Bonus Points.

## **Mengapa siklus umpan balik berulang yang baru tidak memiliki reviewer?**
Pekerjaan harian menyalin bidang siklus tetapi tidak menyalin daftar rekan kerja, bawahan, reviewer lain, atau key result. Tambahkan reviewer ke siklus baru.

## **Bisakah karyawan memperbarui key result-nya sendiri?**
Bisa, ketika saklar **Self Employee Progress Update** pada objective aktif. Mematikannya menyembunyikan kotak input tetapi tidak menghentikan permintaan yang dikirim dengan cara lain, sehingga ini bukan pengaturan keamanan.

## **Ke mana Objective Templates pergi?**
Tabnya hilang dari Configuration. Halamannya masih bekerja di `/pms/objective-template-list-view/`, tetapi tidak ada yang menautinya, dan ia mencantumkan semua objective, bukan hanya template.

## **Apa yang terjadi ketika key result mencapai targetnya?**
Atur nilai saat ini sama dengan target dan key result akan menutup dirinya sendiri. Nilai di atas target ditolak.

## **Siapa yang dapat melihat anonymous feedback?**
MAX HRMS tidak mencatat siapa yang menulisnya. Pada workspace kami, administrator melihat keenam entri dan karyawan biasa tidak melihat apa pun.

## **Mengapa My Objectives menampilkan "0 Key results"?**
Pada salinan pengujian lokal sebelumnya, daftar My Objectives menampilkan 0 pada kolom Key Results meskipun karyawan memiliki key result ( sebuah objective menampilkan 0 untuk karyawan yang memiliki tiga), sementara All Objectives menampilkan jumlah yang benar. Pada workspace demo, kolom tersebut menampilkan angka yang benar (3 untuk "Launch the new Customer Portal"), sehingga masalahnya tergantung pada cara objective ditugaskan. Jika Anda melihat 0, buka objective tersebut untuk melihat key result-nya.
