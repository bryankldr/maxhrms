# **Konfigurasi Helpdesk**

**Configuration** menampung daftar yang diandalkan modul: manajer departemen, jenis tiket, dan tag tiket. Buka dari **Tickets → Configuration**.

**Tickets → Configuration** terlihat oleh siapa pun yang memiliki salah satu dari `helpdesk.view_departmentmanager`, `helpdesk.view_tickettype`, atau `base.view_tags`. Halaman memiliki tiga tab, masing-masing dengan lencana hitungan, kotak pencarian, dan tombol **Create**: **Department Managers**, **Ticket Types**, dan **Ticket Tags**. Setiap catatan di dalamnya dapat diedit dan dihapus oleh pengguna dengan izin yang sesuai.

Setiap tab dibuka dengan judul dan deskripsi satu baris (misalnya "Department managers: Assign managers responsible for helpdesk tickets per department."). Tab tanpa catatan menampilkan "No records available at the moment", yang merupakan tampilan Department Managers sampai manajer pertama ditambahkan.

- **Department Managers** adalah yang membuat tiket yang dirutekan ke departemen benar-benar sampai ke tujuan: pilih karyawan dan departemen tempat mereka menangani tiket. **Karyawan yang Anda pilih harus termasuk ke departemen tersebut.** Anda tidak dapat menempatkan orang HR untuk menangani tiket IT, misalnya. Orang yang sama tidak dapat ditambahkan ke satu departemen dua kali, dan satu departemen dapat memiliki beberapa manajer. Sampai manajer ditambahkan, tab menampilkan "No records available at the moment".

![Tab Department Managers](media/helpdesk-department-managers.png)

*Department Managers: siapa yang bertanggung jawab atas tiket tiap departemen.*

- **Ticket Types** adalah yang dituju kolom Type pada tiket. Masing-masing memiliki judul, jenis (Suggestion, Complaint, Service Request, Meeting Request, Anonymous Complaint, atau Others), dan **Prefix** pendek hingga 3 karakter. Prefix menjadi kode tiket yang dapat dibaca manusia yang digunakan di seluruh aplikasi, misalnya `PAY-031`.

![Tab Ticket Types dengan Title, Type, dan Prefix](media/helpdesk-ticket-types.png)

*Ticket Types, dengan prefix yang membangun ID tiap tiket.*

- **Ticket Tags** adalah kumpulan tag bersama, ditampilkan sebagai label berwarna pada tiket.

![Tab Ticket Tags dengan titik warna per tag](media/helpdesk-ticket-tags.png)

*Ticket Tags, masing-masing dengan warnanya.*
