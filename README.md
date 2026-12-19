\# Auto Kuesioner CIS IT Del



Skrip otomasi berbasis Python dan Playwright untuk membantu mengisi kuesioner evaluasi di `cis.del.ac.id` secara otomatis untuk semua kuesioner berstatus \*\*New\*\*.



\## Prasyarat

\- \*\*Python 3.10+\*\* sudah terpasang di komputer.

\- \*\*Google Chrome\*\* sudah terpasang (skrip menggunakan `channel="chrome"` agar kompatibel dengan Windows Security / Smart App Control).



\## Cara Instalasi

1\. Unduh atau clone repositori ini:

&#x20;  ```bash

&#x20;  git clone https://github.com

&#x20;  cd auto-kuesioner-cis

&#x20;  ```

2\. Instal library yang dibutuhkan:

&#x20;  ```bash

&#x20;  py -m pip install -r requirements.txt

&#x20;  ```



\## Cara Menjalankan

1\. Jalankan perintah berikut di terminal/CMD:

&#x20;  ```bash

&#x20;  py auto\_cis.py

&#x20;  ```

2\. Masukkan \*\*Username\*\*, \*\*Password\*\* CIS, serta pilihan skala jawaban (`SS`, `S`, `CS`, `TS`, atau `STS`).

3\. Browser Google Chrome akan terbuka dan otomatis mengisi seluruh kuesioner yang masih aktif.

4\.

