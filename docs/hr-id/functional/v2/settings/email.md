# **Email Servers, Templates, dan Automations**

Ketiga halaman ini menentukan bagaimana MAX HRMS mengirim email dan apa isinya. **Email Servers** menyimpan koneksi ke penyedia email Anda, **Email Templates** menyimpan redaksinya, dan **Email Automations** menentukan kapan sebuah template dikirim kepada siapa. [Candidate Portal](/hr-id/functional/v2/settings/candidate-portal) terkait karena kandidat menerima tautan portal mereka melalui email (template *Candidate Portal Login* tersedia untuk itu), meskipun entri menu-nya berada di bawah **Settings → Recruitment**.

## **Email Servers**

Buka **Settings → Email → Email Servers** (`/settings/mail-server-conf/`). Di sinilah Anda memberi tahu MAX HRMS server email keluar (SMTP) mana yang akan digunakan untuk semua email yang dikirimnya: undangan, pesan kata sandi, pemberitahuan cuti dan payslip, serta automations. Halaman ini hanya mengirim email. Ia tidak membaca kotak masuk Anda.

Sebagai administrator Anda melihat halaman ini. Tiga akun lain yang kami coba (Ravi, Sofia, dan Tom) diarahkan kembali ke dashboard mereka saat mengetik alamat tersebut, dan mereka tidak memiliki grup Email pada Settings. Di balik itu, halaman memerlukan izin *view mail server*. Tombol Create memerlukan *add*, ikon edit memerlukan *change*, dan ikon hapus memerlukan *delete* (dibaca dari kode produk). Ikon uji email ditampilkan kepada semua orang yang dapat membuka daftar.

![Halaman Email Servers dengan satu server terkonfigurasi](media/settings-email-servers.png)

1. Grup Email pada menu Settings
2. Create
3. Daftar server email
4. Tombol-tombol baris untuk uji, edit, dan hapus

Daftarnya memiliki tiga kolom: **Host User** (nama login), **Host** (alamat server), dan **Company**. Perusahaan contoh memiliki satu server, `hr-notifications@lakesideworks.example` pada `smtp.lakesideworks.example`, untuk Lakeside Works Inc. Baris server utama diberi warna. Tombol-tombol baris, dari kiri, adalah **Test email**, **Edit**, dan **Delete**. Kami membuka jendela edit dan uji lalu menutupnya kembali. Kami tidak pernah mengirim email uji atau menyimpan perubahan.

**Test email** membuka jendela kecil *Send Test Email* dengan satu bidang, **To email**, dan tombol **Send Email**. Ia mengirim pesan singkat melalui server baris tersebut dan memberi tahu Anda "Mail sent successfully" atau menampilkan kesalahan (dibaca dari kode produk).

::: info Setelah 2.4.0: Test email kini benar-benar menguji
(dibaca dari sumber 2 Desember 2026; tidak dijalankan). Pada 2.4.0 pengujian terhubung dengan pengaturan perusahaan orang yang masuk, belum tentu baris yang Anda klik, dan ia menghormati **Fail Silently**, sehingga server yang rusak tetap bisa mengatakan "Mail sent successfully". Pada sumber terbaru pengujian terhubung dengan **baris yang Anda klik**, mengabaikan Fail Silently, dan menampilkan kesalahan yang sebenarnya. Jika server tidak menerima apa pun ia mengatakan "The mail server did not accept the mail." Hanya email yang diterima server yang menghasilkan "Mail sent successfully".
:::

![Jendela Update Mail Server menampilkan semua bidang](media/settings-email-servers-form.png)

1. Host dan port
2. Detail pengirim dan login
3. TLS dan SSL
4. Fail Silently dan Primary Mail Server
5. Use Dynamic Display Name dan batas waktu pengiriman
6. Save

| Bidang | Fungsinya |
|---|---|
| **Email Host** (wajib) | Alamat server SMTP penyedia Anda, misalnya `smtp.example.com`. |
| **Email Port** (wajib) | Nomor port. 587 adalah pilihan umum dengan TLS, 465 dengan SSL. Contoh menggunakan 587. |
| **Default From Email** (wajib) | Alamat pengirim yang ditampilkan pada email yang keluar dengan nama tampilan tetap. |
| **Email Host Username** (wajib) | Login untuk server SMTP. Ini juga nama yang ditampilkan dalam daftar. |
| **Display Name** (wajib) | Nama yang ditampilkan di samping alamat pengirim, misalnya "Lakeside Works HR". |
| **Email Authentication Password** (wajib) | Kata sandi SMTP. Lihat peringatan di bawah. |
| **Use TLS** | Mengenkripsi koneksi dengan STARTTLS. Aktif secara bawaan. |
| **Use SSL** | Mengenkripsi koneksi sejak byte pertama. Nonaktif secara bawaan. TLS dan SSL tidak dapat aktif keduanya. MAX HRMS menolak menyimpan dan menyatakan keduanya saling eksklusif (dibaca dari kode produk). |
| **Fail Silently** | Ketika aktif, kesalahan saat mengirim ditelan, sehingga email yang gagal tidak menampilkan pesan apa pun. Nonaktif secara bawaan pada server baru tetapi aktif di contoh, yang berarti koneksi rusak di sana tidak akan terdeteksi. Matikan selama Anda mengatur. (Setelah 2.4.0 tombol **Test email** mengabaikan sakelar ini, sehingga pengujian selalu menampilkan hasil sebenarnya.) |
| **Primary Mail Server** | Menandai server cadangan. MAX HRMS menggunakan server yang diatur untuk perusahaan orang yang masuk dan kembali ke server utama ketika perusahaan tidak memiliki satu pun. Menandai server sebagai utama menghapus tanda pada yang lain, dan server pertama yang disimpan menjadi utama dengan sendirinya (dibaca dari kode produk). |
| **Use Dynamic Display Name** | Ikon info menjelaskannya: nama tampilan diambil dari orang yang memicu email tersebut. Ketika aktif, pemberitahuan cuti keluar sebagai "Maya Chen &lt;her work email>" dan balasan kembali kepadanya, bukan "Lakeside Works HR". Aktif secara bawaan. Beberapa penyedia email menolak mengirim dari alamat selain yang Anda gunakan untuk login. Jika email ditolak, matikan opsi ini. |
| **Email Send Timeout (Seconds)** (wajib) | Berapa lama MAX HRMS menunggu server sebelum menyerah. Contoh menggunakan 5. |

Perusahaan diisi untuk Anda dan disembunyikan. Satu perusahaan hanya dapat memiliki satu server. Menyimpan server kedua untuk perusahaan yang sama ditolak dengan "A mail server is already set up for this company. Edit the existing one instead." (dibaca dari kode produk). Ikon hapus meminta Anda mengonfirmasi. Anda tidak dapat menghapus satu-satunya server ("You have only 1 Mail server configuration that can't be deleted"), dan menghapus server utama lebih dulu meminta Anda memilih pengganti (juga dibaca dari kode produk; kami tidak menghapus apa pun).

::: warning
Kotak kata sandi adalah kotak teks biasa, sehingga kata sandi dapat dibaca di layar oleh siapa pun yang dapat membuka **Edit**. Contoh menunjukkan teks pengganti, bukan kata sandi asli. Berikan izin *change mail server* hanya kepada orang yang akan Anda percayakan kata sandi tersebut, dan jangan ambil tangkapan layar jendela ini dengan kata sandi asli di dalamnya.
:::

## **Email Templates**

Buka **Settings → Email → Email Templates** (`/settings/mail-templates-view/`). Template adalah isi email yang tersimpan. Email Automations memilih salah satunya dari daftar ini saat mengirim. Orang yang sama yang dapat melihat Email Servers juga melihat halaman ini (izin *view mail template*). **View Template** memerlukan *change*, **Create** memerlukan *add*, dan ikon pada setiap kartu memerlukan *delete* (dibaca dari kode produk).

![Halaman Email Templates dengan kartu-kartu template](media/settings-email-templates.png)

1. Grup Email
2. Create
3. Judul template beserta ikon duplikat dan hapusnya
4. Pratinjau isi
5. View Template

Setiap template adalah kartu dengan judulnya, pratinjau isinya, dan tombol **View Template**. Pratinjau menampilkan placeholder sebagai teks biasa, seperti <code v-pre>{{ instance.employee_first_name }}</code>, karena mereka hanya diisi saat email dikirim. Tidak ada kotak pencarian atau filter. Perusahaan contoh memiliki sembilan template: Time off request approved, Time off request declined, Welcome to Lakeside Works, Your payslip is ready, Interview invitation, Open enrollment reminder, Equipment checkout confirmation, Mid-year review reminder, dan Candidate Portal Login.

![Jendela Update Template dengan editor teks kaya](media/settings-email-templates-form.png)

1. Title
2. Editor isi
3. Petunjuk tentang mengetik {
4. Save

- **Title** wajib diisi, harus unik, dan dapat mencapai 100 karakter (dibaca dari kode produk). Anda memilih template berdasarkan nama ini dalam sebuah automation.
- **Body** adalah editor teks kaya dengan tombol-tombol biasa: gaya, tebal, garis bawah, font, warna, daftar, perataan, tabel, tautan, gambar, video, layar penuh, dan tampilan kode.
- **Placeholders.** Di bawah editor, petunjuk menyatakan "Type '{' to get sender or receiver data". Mengetik `{` membuka daftar seperti *Receiver|Full name*, *Sender|Company*, atau *Candidate|Interview Table*. Memilih salah satunya menyisipkan placeholder seperti <code v-pre>{{instance.get_full_name}}</code>. Dalam sebuah automation, `instance` adalah record yang dipilih di bawah **Mail Details** (penerima), `self` adalah orang yang melakukan perubahan, dan `model_instance` adalah record yang berubah. Template contoh *Time off request approved* menggunakan <code v-pre>{{ instance.employee_first_name }}</code> untuk sapaan dan <code v-pre>{{ model_instance.start_date }}</code> untuk tanggal-tanggalnya (dibaca dari kode produk).
- **Company** diisi untuk Anda dan disembunyikan.

**Duplicate** (ikon pertama pada kartu) membuka template dalam jendela agar Anda dapat menyimpan salinannya. Judul harus unik, jadi ubah judulnya terlebih dahulu. **Delete** (ikon merah) menanyakan "Do you want to delete this template?" dan langsung menghapusnya.

::: warning Hati-hati
Menghapus template juga menghapus setiap automation yang menggunakannya, karena automation terikat pada template (dibaca dari kode produk; kami tidak menghapus apa pun).
:::

Saat Anda menyimpan, MAX HRMS membersihkan isi dan hanya menyimpan format dasar: paragraf, tebal, miring, garis bawah, daftar, pemisah baris, garis, tabel, tautan, dan teks berwarna. Markup lain, seperti gambar, judul, dan skrip, dibuang (dibaca dari kode produk). Kirim email uji ke diri sendiri melalui sebuah automation sebelum Anda mengandalkan tata letak yang rumit.

## **Email Automations**

Buka **Settings → Email → Email Automations** (`/settings/mail-automations-view/`). Automation adalah aturan berbentuk "ketika record jenis ini dibuat atau diubah dan memenuhi kondisi ini, kirim template ini kepada orang-orang ini". Ia memiliki empat komponen penyusun:

| Komponen | Di mana Anda mengaturnya |
|---|---|
| **Trigger**: kapan memeriksa | *Model* (jenis record) dan *Trigger Condition* (saat dibuat atau saat diperbarui) |
| **Condition**: record mana yang dihitung | Tabel *Condition* |
| **Receiver**: siapa yang menerimanya | *Mail To*, *Also Sent to*, dan *Mail Details* |
| **Template**: apa yang dikatakan | *Mail Template* (dan *Template Attachments*) |

Anda memerlukan izin *view mail automation* untuk membuka halaman. Ravi, Sofia, dan Tom diarahkan ke dashboard mereka. Tombol **Create** dan menu **Actions** memerlukan izin *add*, tetapi jendela buat dan edit itu sendiri memerlukan *change*. Seseorang yang hanya memiliki *add* akan melihat tombolnya tetapi ditolak, jadi berikan keduanya (dibaca dari kode produk).

![Daftar Email Automations dengan lima automation](media/settings-email-automations.png)

1. Grup Email
2. Actions
3. Create
4. Daftar automation dengan tombol edit dan hapusnya

Daftar menampilkan **Title**, **Model**, **Trigger**, **Delivery Channel**, dan **Email Mapping** (siapa yang menerimanya, misalnya *Employee > Get email*). Kolom Model menampilkan jalur internal produk, seperti `leave.models.LeaveRequest`. Klik baris untuk jendela detail dengan ikon edit dan hapus. Perusahaan contoh memiliki lima automation: pemberitahuan payslip (saat diperbarui, email dan notifikasi), email sambutan untuk rekrutan baru (saat dibuat), pemberitahuan permohonan cuti baru kepada manajer (saat dibuat, hanya notifikasi), serta pemberitahuan cuti ditolak dan disetujui (keduanya saat diperbarui).

**Actions** berisi dua item. **Load Automations** dijelaskan di bawah. **Refresh Automations** dijelaskan pada bagian "Perubahan memerlukan refresh". Kami tidak menekan Refresh.

![Jendela edit automation "Time off approved"](media/settings-email-automations-form.png)

1. Title dan Model
2. Mail To dan Mail Details
3. Trigger Condition dan Mail Template
4. Also Sent to dan Choose Delivery Channel
5. Tabel Condition
6. Save

Gambar menunjukkan automation contoh "Time off approved: notify the employee". Kami membuka jendela editnya dan jendela **Create** kosong, lalu menutup keduanya tanpa menyimpan.

| Bidang | Fungsinya |
|---|---|
| **Title** (wajib, unik) | Nama dalam daftar, sekaligus **baris subjek** emailnya. Dapat berisi placeholder, misalnya <code v-pre>Review Leave Request - {{ instance.employee_id }}</code>. Dalam judul, `instance` adalah record yang berubah itu sendiri (dibaca dari kode produk). |
| **Model** (wajib) | Jenis record yang akan diawasi, seperti LeaveRequest, Employee, Payslip, atau Candidate. Daftarnya mencakup hampir setiap jenis record dalam MAX HRMS. Memilih satu akan mengisi bidang-bidang berikutnya. |
| **Mail To** (wajib) | Siapa yang menerimanya. Pilihannya berasal dari orang-orang yang terhubung dengan record tersebut, misalnya *(LeaveRequest) Employee's mail*, *Reporting Manager's mail*, atau *Created by's mail*. Anda dapat memilih beberapa. |
| **Mail Details** (wajib) | Record mana yang mengisi `instance` dalam template, misalnya *Employee (Template context)*. Pilihan yang berakhiran "(As a mail template)" menggunakan bidang teks panjang record sebagai isi email itu sendiri (dibaca dari kode produk). |
| **Trigger Condition** (wajib) | **On Create**, **On Update**, atau **On Delete**. Lihat peringatan di bawah tentang On Delete. |
| **Mail Template** | Template yang akan dikirim. Opsional hanya ketika Mail Details menunjuk ke bidang teks panjang. |
| **Also Sent to** | Karyawan yang menerima salinan email (Cc), dipilih dengan kotak pencarian dan filter. |
| **Choose Delivery Channel** (wajib) | **Send as Email** (bawaan), **Send as Notification** (pesan pada lonceng notifikasi orang tersebut, menggunakan isi sebagai teks biasa), atau **Send as Email and Notification**. |
| **Template Attachments** | Template lain yang dilampirkan pada email sebagai PDF bernama *Document* (dibaca dari kode produk). |
| **Condition** (wajib) | Uji yang harus dilewati sebuah record. Lihat di bawah. |
| **Active** | Automation yang tidak aktif diabaikan. |
| **Save And Add Another** | Hanya tampil saat membuat. Menyimpan dan membuka formulir kosong. |

**Tabel Condition.** Setiap baris memiliki **Code** (C1, C2, dan seterusnya), **Field**, **Condition**, **Value**, dan **Logic** (And atau Or) yang menghubungkannya ke baris berikutnya. Daftar Field berisi bidang record itu sendiri dan bidang orang serta item yang terhubung dengannya, misalnya *Employee > Email* atau *Leave Type > Name*. Contoh menggunakan satu baris: Status == Approved. Workspace menawarkan `==` dan `!=` saja. Tombol kecil pada setiap baris menyalin atau menghapusnya, dan ikon panah melingkar pada header memuat ulang tabel (tombol salin dan hapus dibaca dari desain formulir; kami tidak menekannya).

Dua aturan dari kode produk yang perlu diketahui:

- Record yang tidak memenuhi kondisi tidak mengirim apa pun, dan kondisi wajib ada, jadi tidak ada opsi "kirim untuk semuanya".
- Untuk **On Update**, MAX HRMS hanya mengirim ketika nilai yang dipakai dalam kondisi berubah sejak sebelum penyimpanan. Menyetujui permohonan cuti memicu "Time off approved" satu kali, bukan pada setiap edit berikutnya.

::: warning On Delete tidak berfungsi
Daftar Trigger Condition menawarkan **On Delete**, tetapi produk hanya menghubungkan automation ke penyimpanan, sehingga tidak ada email yang dikirim ketika record dihapus (dibaca dari kode produk; kami tidak menguji penghapusan). Jangan membangun proses di atasnya.
:::

**Perubahan memerlukan refresh.** Setelah Anda menyimpan, mengedit, memuat, atau menghapus automation, banner kuning muncul: "Refresh required. Mail automation changes will not take effect on records until you run Refresh Automations." Buka **Actions → Refresh Automations** untuk menerapkannya (dibaca dari kode produk; kami tidak menekannya).

**Siapa pengirimnya.** Email keluar atas nama orang yang melakukan perubahan, dan balasan kembali kepadanya. Sebuah automation juga memerlukan orang yang sedang masuk untuk berjalan sama sekali. Perubahan yang dilakukan pekerjaan latar belakang tanpa ada yang masuk tidak mengirim email (dibaca dari kode produk).

![Jendela Load Automations dengan automation siap pakai](media/settings-email-automations-load.png)

1. Kartu automation siap pakai dengan kotak centangnya
2. Tombol Add

**Actions → Load Automations** membuka automation siap pakai yang dibawa MAX HRMS: review permohonan cuti, review alokasi cuti, kandidat baru, wawancara, manajer rekrutmen, manajer tahap, dan lainnya. Centang yang Anda inginkan dan tekan **Add**. MAX HRMS menambahkan setiap automation, beserta templatenya jika Anda belum punya yang bernama sama. Automation dengan judul yang sama dengan yang sudah Anda miliki dilewati dengan pesan "already exists" (dibaca dari kode produk). Kami membuka jendela dan menutupnya tanpa menekan Add.
