# **Tampilan Manajer dan HR**

Manajer pelapor dan pengguna HR mendapatkan halaman analitik yang sama seperti administrator, dengan lebih sedikit kartu dan grafik.

Kedua tampilan ini terlihat sama seperti milik administrator, dengan lebih sedikit kartu dan grafik. Kami masuk sebagai masing-masing.

**Manajer pelapor** tanpa izin tambahan:

![Tampilan manajer dengan kartu KPI tim dan Department Headcount untuk seluruh perusahaan](media/dashboard-manager-view.png)

1. Kartu KPI
2. Department Headcount
3. Tombol Dasbor Saya
4. Panel Announcements

*Kartu menunjukkan tim; Department Headcount tetap menampilkan seluruh perusahaan.*

Kartu menghitung 18 karyawan, yaitu tim manajer. Tetapi **Department Headcount** dan **Gender Distribution** menunjukkan 35, seluruh perusahaan. Kedua grafik ini tidak dibatasi pada tim Anda, bahkan untuk manajer. Anggap keduanya sebagai grafik perusahaan.

Manajer tidak memiliki izin cuti, sehingga dua grafik cuti tidak muncul; halaman hanya memiliki Department Headcount, Attendance Daily Overview, dan Gender Distribution. Attendance Daily Overview muncul untuk setiap manajer. Pada salinan uji sebelumnya ia mencantumkan hanya departemen manajer itu sendiri. Pada workspace demo ia kosong karena belum ada yang absen. Panel Pending Approvals hanya menghitung permintaan tim (20 untuk manajer ini, dibandingkan 39 untuk administrator):

![Tampilan manajer dengan grafik Attendance khusus tim dan panel Pending Approvals](media/dashboard-manager-approvals.png)

1. Attendance Daily Overview
2. Pending Approvals

*Grafik kosong hari ini karena belum ada yang absen. Pending Approvals hanya menghitung permintaan tim.*

**Pengguna HR** (dengan *view employee* dan *view leave request*) melihat angka seluruh perusahaan pada kartu:

![Tampilan HR dengan kartu KPI seluruh perusahaan, Leave Trends, dan tombol Kustomisasi](media/dashboard-hr-view.png)

1. Kartu KPI
2. Leave Trends
3. Kustomisasi

*Kartu menampilkan semua orang.*

Pengguna HR tidak memiliki izin rekrutmen, sehingga grafik Recruitment Pipeline tidak ditampilkan. Hire vs Turnover ditampilkan, begitu juga grafik cuti, Department Headcount, Gender Distribution, dan Attendance Daily Overview:

![Tampilan HR dengan Hire vs Turnover](media/dashboard-hr-charts.png)

1. Hire vs Turnover

*Grafik ini muncul karena pengguna dapat melihat karyawan.*

Pada workspace demo pengguna HR ini juga melihat panel Pending Approvals (31 menunggu: 17 cuti, 10 kehadiran, dan 4 permintaan reimbursement), karena akun tersebut memegang izin persetujuan untuk mereka. Pada salinan uji sebelumnya, pengguna HR tanpa izin persetujuan yang bukan manajer siapa pun tidak melihat panel sama sekali.
