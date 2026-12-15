# **Dasbor Survei**

**Dasbor Survei** menampilkan berapa banyak survei yang terbuka, berapa banyak orang yang diundang, dan berapa banyak yang telah menjawab.

![Dasbor Survei dengan empat kartu, dua grafik, dan daftar survei terbaru](media/survey-dashboard.png)

*Dasbor Survei.*

**Survei → Dasbor** (memerlukan `surveys.view_survey`). Dasbor ini menampilkan angka
seluruh perusahaan; tidak ada pemilih tanggal, dan tidak dibatasi pada survei Anda sendiri.

## **Kartu**

- **Survei terbuka**: survei yang statusnya **Buka**. Klik untuk membuka daftar
  Survei yang difilter ke status Buka.
- **Diundang (survei terbuka)**: undangan yang dimiliki survei terbuka, satu per
  karyawan per survei. Klik membuka daftar yang difilter yang sama.
- **Terjawab**: undangan yang dikirim pada **semua** survei, sepanjang waktu. Klik
  membuka daftar Survei yang hanya menampilkan survei dengan setidaknya satu jawaban.
- **Tingkat respons**: terjawab sepanjang waktu dibagi dengan diundang sepanjang waktu. Kartu ini tidak dapat diklik. Arahkan kursor ke kartu untuk melihat rumus dengan angka sebenarnya.

Perhatikan bahwa **Terjawab** dan **Tingkat respons** bersifat sepanjang waktu, sedangkan **Survei
terbuka** dan **Diundang** hanya menghitung survei yang terbuka, sehingga kartu-kartu tidak saling dapat dibagi.

## **Grafik dan daftar**

- **Respons dalam 30 hari terakhir**: respons yang dikirim per hari. Draf tidak
  dihitung.
- **Berdasarkan departemen (survei terbuka)**: untuk undangan survei terbuka, satu batang per
  departemen dibagi menjadi **Terjawab** dan **Menunggu**. Karyawan tanpa
  departemen dikelompokkan sebagai "Tanpa departemen".
- **Survei terbaru**: delapan survei terbaru dengan statusnya dan
  terjawab / diundang. Klik salah satu untuk membukanya.

---
