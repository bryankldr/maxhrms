# **Tiket**

**Tickets** adalah tempat Anda mengajukan tiket, merutekannya, mengambilnya (claim), dan mengerjakannya hingga selesai. Buka dari **Tickets → Tickets**.

**Tickets → Tickets** memiliki tiga tab, masing-masing dengan lencana hitungan:

- **My Tickets**: tiket yang Anda miliki.

![Daftar My Tickets dengan tombol status dan dropdown status inline](media/tickets-my-tickets.png)

*My Tickets: tiket yang Anda miliki, dengan status dan prioritas dapat diedit di baris.*

- **Suggested Tickets**: tiket yang dirutekan ke departemen, jabatan, atau Anda secara pribadi yang belum ada yang ditugaskan (milik Anda untuk *di-claim*), plus yang sudah ditugaskan kepada Anda.
- **All Tickets**: tiket jalur pelaporan Anda, atau setiap tiket jika Anda memiliki `helpdesk.view_ticket`. Hanya terlihat oleh manajer pelapor dan pemegang izin.

![Daftar All Tickets](media/tickets-all-tickets.png)

*All Tickets: tiket jalur pelaporan Anda, atau setiap tiket dengan izin melihat.*

## **Daftar tiket**

Di atas daftar ada kotak pencarian, sakelar **list / kanban**, **Filter**, **Actions**, dan **Create**. Deretan tombol status (**New**, **In Progress**, **On Hold**, **Resolved**, **Canceled**) memfilter daftar menurut status dengan satu klik, dan baris diberi kode warna menurut status.

Halaman dibuka dengan chip filter **Is open: True** yang sudah diterapkan, sehingga hanya menampilkan tiket terbuka (New, In Progress, dan On Hold). Tiket Resolved dan Canceled tetap di luar daftar sampai Anda mengklik tombol status untuknya, atau menghapus chip dengan tanda silangnya. **Save** menyimpan filter saat ini, dan tanda silang merah menghapusnya. Lencana tab (misalnya 1, 5, dan 8) menghitung tiket di bawah filter yang sama.

Kolom daftar adalah Ticket ID, Title, Owner, Type, Forward to, Assigned to, Status, Priority, Deadline, Tags, dan Actions. Status dan prioritas dapat diubah langsung di baris. Mengklik bagian lain baris membuka tiket. Tindakan baris adalah **archive**, **edit**, dan **delete**.

- **Tampilan kanban** menampilkan tiket yang sama sebagai kartu, dengan satu kolom per status (New, In Progress, On Hold, Resolved, Canceled), masing-masing dengan lencana hitungan dan panah lipat. Kartu menampilkan judul dengan ticket ID-nya, pemilik, dan bintang prioritas, dan memiliki menu.

![Tampilan kanban tiket dengan satu kolom per status](media/tickets-kanban.png)

*Tampilan kanban mengelompokkan tiket yang sama menurut status.*

- **Search** dapat dipersempit ke Owner, Ticket Type, atau Company.
- **Filter** menawarkan Owner, Ticket Type, Assigned To, Tags, Department, rentang tenggat, rentang tanggal dibuat, serta sakelar Open, Overdue, dan Unassigned.
- **Group by** menawarkan Owner, Ticket Type, Status, Priority, Tags, Assigner, dan Company.
- **Select** beberapa baris untuk menggunakan **Actions**: Archive, Unarchive, atau Delete secara massal. Baris yang dipilih juga dapat diperbarui massal untuk jenis tiket, status, prioritas, penerima tugas, dan tag.
- Tiket **Archived** meninggalkan daftar normal dan dasbor. Tiket dapat dikembalikan dengan Unarchive.

## **Membuat dan merutekan tiket**

Formulir **Create Ticket** meminta **Title**, **Owner**, **Description**, **Ticket Type**, **Priority**, **Assigning Type**, dan **Forward To** (semua wajib), plus **Deadline**, **Tags**, dan **Attachments** opsional. Deskripsi adalah editor rich-text dengan tebal, garis bawah, font, daftar, tabel, tautan, gambar, sakelar layar penuh, dan tampilan kode. Prioritas dimulai dari **Low**. Formulir memiliki tombol **Save** dan **Save And Add Another**. Pilihan routing adalah **Assigning Type**: **Department** atau **Job Position**, diikuti dengan tujuan penerusan.

![Formulir Create Ticket](media/ticket-create.png)

*Mengajukan tiket dan memilih ke siapa tiket diteruskan.*

- **Owner**: secara bawaan pemilik adalah Anda. Manajer dapat mengajukan tiket atas nama orang yang mereka kelola.
- **Deadline** hanya ditampilkan kepada manajer pelapor dan pengguna dengan `helpdesk.change_ticket`, dan tidak boleh tanggal lampau. Ketika kolom ditampilkan, kolom dimulai terisi tanggal hari ini.
- **Attachments** dapat ditambahkan saat membuat tiket. Banyak berkas dapat ditambahkan sekaligus.
- **Tags** dapat dipilih, dan pengguna yang mengelola orang atau memiliki `base.add_tags` dapat membuat tag baru dari kolom yang sama.
- Tidak ada yang ditugaskan otomatis. Tiket menjadi terlihat di bawah **Suggested Tickets** departemen atau jabatan tersebut, untuk diambil seseorang.
- Pemilik tiket, setiap penerima tugas, dan manajer departemen mendapat notifikasi dalam aplikasi, dan email dikirim di latar belakang.
- Jika departemen tidak memiliki **Department Manager** yang dikonfigurasi (lihat [Konfigurasi Helpdesk](/hr-id/functional/v2/helpdesk/configuration)), tiket tetap dibuat dan tetap dapat diambil. Tiket hanya tidak terperhatikan sampai seseorang memeriksa Suggested Tickets. Jika departemen memiliki lebih dari satu manajer, hanya yang pertama yang dikembalikan yang diberi tahu, meski siapa pun dari mereka sama-sama berwenang bertindak atasnya.

**Ticket Type dan Assigning Type bersifat independen.** *Ticket Type* mengkategorikan jenis permintaan dan menyediakan prefix ID. *Assigning Type* mengendalikan ke siapa tiket dirutekan.

Tidak ada perhitungan otomatis SLA berbasis prioritas. **Deadline** adalah tanggal biasa yang Anda atur sendiri. Tidak ada yang menurunkannya dari prioritas atau jenis, dan tidak ada yang mengeskalasi, menugaskan ulang, atau memberitahu siapa pun ketika tenggat terlewat. Tiket terbuka hanya menampilkan ikon jam (hijau jika jatuh tempo nanti, kuning jika jatuh tempo hari ini, merah jika lewat tenggat, dengan tooltip seperti "Overdue by 3 days") dan menunggu sampai ada orang bertindak.

## **Halaman tiket**

Mengklik tiket membuka halaman detailnya.

![Halaman tiket dengan detail dan linimasa aktivitas](media/ticket-detail.png)

*Halaman sebuah tiket, dengan satu linimasa aktivitas untuk komentar dan perubahan yang dilacak.*

- Panel kiri menampilkan judul tiket, dropdown **Status**, dan panah sebelumnya / berikutnya. Di bawahnya adalah **Ticket ID**, **Owner**, tanggal **Created**, **Deadline** (tanggal yang dapat diubah di tempat), bintang **Priority**, **Last Activity**, dan **Tags**. Baris **Responsibility** menunjukkan sisa waktu hingga tenggat ("Due in 3 days", "Due Today", atau "74 days overdue" berwarna merah), dengan **Forwarded to** dan **Assigned to** di bawahnya. Masing-masing memiliki tombol pensil untuk mengubahnya, dan Assigned to juga memiliki tombol mata untuk melihat siapa yang ditugaskan. Zona jatuh **Documents** menampung lampiran. Di halaman, ID ditulis tanpa tanda hubung (HRC006), tidak seperti di daftar (HRC-006).
- Sisi kanan dibuka dengan deskripsi tiket, beserta pemilik dan tanggal, serta tombol **Edit**. Di bawahnya, satu **linimasa aktivitas** mencantumkan komentar dan setiap perubahan yang dilacak pada tiket (status, prioritas, tenggat, penerima tugas, dan sebagainya) berurutan waktu, misalnya "Adam Admin updated Priority: High → Medium". Kotak pesan di bawah ("Write your message here...") mengirim komentar, dengan tombol untuk melampirkan berkas dan menyisipkan tabel.

- **Change Forwarded To** dan **Change Assignees** memungkinkan orang yang berwenang merutekan ulang atau menugaskan ulang tiket.
- Lampiran dapat dilihat dan dihapus dari halaman.

## **Mengambil (claim) tiket**

Dari **Suggested Tickets**, karyawan dapat **claim** tiket. Mengambil menugaskan mereka segera, tanpa langkah persetujuan, dan memberitahu baik mereka maupun pemilik tiket.

![Tab Suggested Tickets dengan tindakan Claim](media/tickets-suggested.png)

*Suggested Tickets: tiket yang belum diambil dan dirutekan kepada Anda, siap di-claim.*

Untuk menugaskan orang lain, gunakan **Change Assignees** pada tiket. Ini lebih sempit daripada mengubah status: hanya pemegang `helpdesk.change_ticket` atau manajer departemen/jabatan yang dapat melakukannya. Pemilik tiket sendiri tidak dapat menugaskan ulang tiketnya sendiri.

## **Status, prioritas, dan penghapusan**

- **Status**: New, In Progress, On Hold, Resolved, Canceled. Tidak ada urutan yang dipaksakan, sehingga status apa pun dapat melompat ke status lain. Status dapat diubah oleh pemilik tiket, siapa pun di Assigned To, manajer departemen/jabatan, atau pemegang `helpdesk.change_ticket`.
- **Priority** adalah penilaian 3-bintang, dapat diubah dengan satu klik langsung dari daftar. Setelah pembuatan, hanya pemegang `helpdesk.change_ticket`, penerima tugas, manajer pelapor pemilik, atau manajer departemen yang dapat mengubahnya (atau tenggat). Orang lain melihat bintang hanya-baca.
- **Arsip dan batal-arsip massal** memerlukan `helpdesk.change_ticket`.
- **Menghapus satu tiket hanya berhasil selama statusnya masih New.** Setelah berpindah ke In Progress atau lebih, penghapusan level-baris diblokir ("The ticket is not in the 'New' status"). **Penghapusan massal tidak memiliki pembatasan tersebut** dan menghapus tiket dalam status apa pun. Perlu diketahui jika Anda terbiasa dengan pagar pengaman hapus-tunggal dan beralih ke pilih-massal. Penghapusan massal memerlukan `helpdesk.delete_ticket`.

## **Komentar dan lampiran**

Halaman tiket memiliki utas komentar, dan baik komentar maupun tiket itu sendiri mendukung lampiran berkas. Komentar dapat diedit dan dihapus. Demi keamanan, berkas dengan ekstensi berikut ditolak saat diunggah: `.html`, `.htm`, `.js`, `.svg`, `.xml`, `.php`, `.py`, `.sh`, `.exe`.

**Berkomentar tidak mengirim notifikasi sama sekali**: bukan ke pemilik, bukan ke penerima tugas, tidak ada. Membuat tiket, mengubah statusnya, menghapusnya, atau menugaskan ulang semuanya mengirim email dan/atau notifikasi. Jika Anda mengandalkan komentar saja untuk memberi tahu seseorang, komentar tidak akan sampai kepada mereka secara otomatis.
