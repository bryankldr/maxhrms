# **Aturan Aset**

Pengaturan Aturan Aset menentukan apakah denda dapat ditambahkan ketika aset
dikembalikan.

![Halaman pengaturan Aturan Aset](media/asset-rule.png)

*Satu-satunya pengaturan aset: apakah pengembalian dapat menambah denda.*

**Settings → Assets → Asset Rule** (memerlukan `asset.view_assetgeneralsetting`,
atau `asset.change_assetgeneralsetting` untuk mengedit) adalah halaman berjudul
**Asset Rules** dengan satu bagian **Asset Fine**, dan spanduk yang
menyatakan pengaturan ini hanya untuk perusahaan yang dipilih. Halaman
menampung satu pengaturan per perusahaan:

- **Enable Asset Fine**: saklar yang tersimpan segera setelah diubah. Ketika
  aktif, dan modul Payroll terpasang, formulir pengembalian menampilkan tombol
  **Add Fine** terhadap karyawan. Orang yang hanya dapat melihat halaman
  melihat sakar tersebut tetapi tidak dapat mengubahnya.
