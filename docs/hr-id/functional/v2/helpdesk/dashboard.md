# **Dasbor Helpdesk**

**Helpdesk Dashboard** menampilkan empat kartu tiket, sekumpulan grafik, dan panel tiket terbaru. Buka dari **Tickets → Dashboard**.

**Tickets → Dashboard** terlihat oleh siapa pun yang memiliki `helpdesk.view_ticket`. Halaman dibuka pada bulan berjalan dan menampilkan empat kartu KPI, sekumpulan grafik, dan panel samping.

![Dasbor Tickets dengan empat kartu, grafik, dan panel Recent Tickets](media/helpdesk-dashboard.png)

*Dasbor Tickets.*

## **Rentang tanggal dan refresh**

- Deretan tombol periode (**Today**, **This Week**, **Last Week**, **This Month**, **Last Month**, **This Year**) dan pemilih tanggal Dari / Sampai membatasi halaman. Bawaan adalah bulan berjalan.
- Halaman menyegarkan dirinya setiap 5 menit. Indikator "3m ago" di sebelah judul menunjukkan refresh terakhir, dan sakaranya mengaktifkan atau mematikan refresh otomatis. Pilihan diingat di browser Anda.
- **Customize** membuka panel samping tempat Anda memilih kartu grafik mana yang ditampilkan. Pilihan disimpan hanya di browser Anda, dan tombol Reset mengembalikan semua kartu.

## **Kartu KPI**

- **Open Tickets**: tiket berstatus New, In Progress, atau On Hold, dengan chip rincian per status.
- **Resolution Rate**: tiket yang diselesaikan dalam periode dibagi tiket yang dibuat dalam periode. Mengarahkan kursor menampilkan angka persis. Ini angka periode, bukan sepanjang masa.
- **Overdue**: tiket yang melewati tenggat dan masih terbuka (New, In Progress, atau On Hold).
- **Unassigned**: tiket New atau In Progress yang belum ada yang ditugaskan ("Awaiting Assignment").

## **Grafik dan panel**

- **Ticket Status**: donat semua tiket dalam periode menurut status. Klik entri legenda untuk menyembunyikan status.
- **Priority Breakdown**: tiket terbuka menurut prioritas (High, Medium, Low).
- **Tickets by Type**: tiket menurut jenis tiket.
- **Tickets by Department**: tiket terbuka menurut departemen orang yang mengajukannya.
- **Ticket Trend**: tiket yang dibuat versus diselesaikan selama 6 bulan hingga akhir periode.
- **Recent Tickets**: tiket terbaru dalam periode, dengan status, ID, pemilik, dan tanggal. **View all** membuka daftar tiket.

Hal yang perlu diketahui:

- **Overdue** adalah keadaan saat ini. Pemilih tanggal tidak mengubahnya. Sebagian besar angka lain mengikuti pemilih dan didasarkan pada tiket yang *dibuat* dalam rentang.
- **Resolved**, Resolution Rate, dan tren bergantung pada tanggal selesai tiket. Tanggal itu dicatat ketika status diubah menjadi Resolved dari dropdown daftar atau halaman detail tiket.
- Tiket yang pemiliknya telah dinonaktifkan, dan tiket yang diarsipkan, dikecualikan dari dasbor.
