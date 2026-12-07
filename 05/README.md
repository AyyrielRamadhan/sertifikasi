# Sertifikat 05 — YugabyteDB Fundamentals

<p align="justify">Laporan ini mendokumentasikan proses penyelesaian sertifikasi <strong>YugabyteDB Fundamentals</strong> dari <strong>YugabyteDB University</strong>. Praktik berfokus pada penggunaan klien lokal, yaitu <strong>pgAdmin 4</strong>, untuk terhubung ke klaster <em>YugabyteDB Managed Free</em>, mengimpor basis data <strong>Northwind</strong> dari file SQL, serta mengeksplorasi fitur YSQL seperti tabel, function, dan trigger.</p>

## 📋 Informasi Sertifikasi

| Komponen       | Keterangan                                                                                                          |
| -------------- | ------------------------------------------------------------------------------------------------------------------- |
| Peserta        | Muhammad Rezky Ayyriel Ramadhan                                                                                     |
| Penyelenggara  | YugabyteDB University                                                                                               |
| Topik          | YugabyteDB Fundamentals                                                                                             |
| Level          | Administrator                                                                                                       |
| Tanggal terbit | 6 Desember 2026                                                                                                     |
| Berlaku hingga | 5 Desember 2028                                                                                                     |
| ID Kredensial  | `v4wy2ejm`                                                                                                          |
| Verifikasi     | [credential.net](https://www.credential.net/5e5e6469-9c1e-44db-a1b4-1beadc35049c#acc.8S9yFu3L)                      |

---

<a id="ringkasan"></a>

## 📌 Ringkasan

<p align="justify">Sertifikasi ini memperkenalkan cara mengakses klaster <strong>YugabyteDB Managed</strong> dari klien lokal. Setelah klaster free-tier dibuat dan diakses melalui <em>Managed Shell</em> berbasis browser, peserta beralih ke <strong>pgAdmin 4</strong> agar dapat menjalankan file SQL yang tersimpan di komputer. Praktik dimulai dengan menambahkan alamat IP lokal ke <em>IP allow list</em>, menghubungkan pgAdmin ke klaster, lalu membuat database <code>northwind</code> dan memuat data dari script DDL serta DML. Selanjutnya peserta memverifikasi 14 tabel Northwind, membuat tabel <code>promotions</code>, membuat function <code>count_rows_of_table</code>, dan memasang trigger audit pada tabel <code>customers</code>.</p>

---

<a id="tujuan"></a>

## 🎯 Tujuan Pembelajaran

Setelah menyelesaikan praktik ini, peserta mampu:

- Menambahkan alamat IP lokal ke <em>IP allow list</em> klaster YugabyteDB Managed.
- Menghubungkan pgAdmin 4 ke klaster YugabyteDB Managed.
- Menggunakan <strong>PSQL Tool</strong> untuk menjalankan perintah SQL dan meta-command psql.
- Mengimpor basis data Northwind dari script DDL dan DML.
- Memverifikasi pembuatan tabel dan isi data melalui pgAdmin maupun konsol.
- Membuat tabel, function, dan trigger sederhana pada YSQL.
- Memahami istilah <em>namespace</em> pada YSQL dan YCQL.

---

<a id="prasyarat"></a>

## 🧰 Prasyarat

- Akun **YugabyteDB Managed** dan klaster free-tier yang berstatus **Active**.
- **pgAdmin 4** yang sudah terpasang.
- Alamat **IPv4 publik** komputer yang akan diizinkan mengakses klaster.
- Kredensial klaster, meliputi host, port, username `admin`, dan password.
- File **`northwind_ddl.sql`** dan **`northwind_data.sql`** yang diunduh dari halaman lab.
- Browser untuk mengakses konsol YugabyteDB Managed.

---

<a id="daftar-isi"></a>

## 🗂️ Daftar Isi

1. [Lab 1 - Menyiapkan pgAdmin 4](#lab-1)
2. [Lab 2 - Menambahkan IP Lokal ke Allow List](#lab-2)
3. [Lab 3 - Menghubungkan pgAdmin ke Klaster](#lab-3)
4. [Lab 4 - Membuka PSQL Tool](#lab-4)
5. [Lab 5 - Mengunduh Script Northwind](#lab-5)
6. [Lab 6 - Membuat Database dan Memuat Data](#lab-6)
7. [Lab 7 - Verifikasi Tabel dan Data](#lab-7)
8. [Lab 8 - Membuat Tabel promotions](#lab-8)
9. [Lab 9 - Membuat Function count_rows_of_table](#lab-9)
10. [Lab 10 - Membuat Trigger Audit](#lab-10)
11. [Sertifikat](#sertifikat)
12. [Kesimpulan](#kesimpulan)

---

## 🚀 Langkah-Langkah Sertifikasi

<a id="lab-1"></a>

### Lab 1 - Menyiapkan pgAdmin 4

<p align="justify">Unduh pgAdmin 4 dari <a href="https://www.pgadmin.org/download/">pgadmin.org/download</a>, pilih sistem operasi yang digunakan, lalu ikuti instruksi instalasi. Setelah aplikasi dijalankan, pgAdmin akan terbuka di browser default dan meminta <em>master password</em> untuk mengamankan kredensial server yang disimpan.</p>

<p align="justify">Simpan master password tersebut. Password ini hanya digunakan untuk membuka pgAdmin dan berbeda dari password klaster YugabyteDB Managed.</p>

---

<a id="lab-2"></a>

### Lab 2 - Menambahkan IP Lokal ke Allow List

<p align="justify">Klaster YugabyteDB Managed hanya dapat diakses dari alamat IP yang terdaftar. Tentukan IPv4 publik komputer terlebih dahulu, misalnya melalui <a href="https://whatismyipaddress.com/">whatismyipaddress.com</a>. Opsi <strong>Detect and add my IP</strong> pada konsol terkadang belum menghasilkan alamat yang dapat dipakai, sehingga verifikasi manual lebih aman.</p>

<p align="justify">Pada konsol YugabyteDB Managed, buka halaman <strong>Clusters</strong>, pilih klaster, lalu masuk ke tab <strong>Settings</strong>. Di bagian <strong>Network Access</strong>, pilih <strong>Add List</strong> untuk membuka panel <em>Add IP Allow List</em>.</p>

<ol>
  <li>Pilih allow list yang sudah ada, atau pilih <strong>Create New List</strong> lalu <strong>Add to Cluster</strong>.</li>
  <li>Isi nama dan deskripsi list.</li>
  <li>Masukkan satu atau beberapa alamat IP atau rentang CIDR, dipisahkan koma atau baris baru.</li>
  <li>Pilih <strong>Save</strong>.</li>
</ol>

<p align="justify">Perubahan allow list memerlukan waktu hingga sekitar 30 detik sebelum aktif. Jika koneksi masih gagal setelahnya, periksa kembali alamat IPv4 yang dimasukkan.</p>

---

<a id="lab-3"></a>

### Lab 3 - Menghubungkan pgAdmin ke Klaster

<p align="justify">Pada konsol, buka tab <strong>Settings</strong> klaster dan catat nilai <strong>host</strong> serta <strong>port</strong>. Di pgAdmin, pilih <strong>Add New Server</strong> atau klik kanan <strong>Servers → Register → Server</strong>.</p>

<p align="justify">Pada tab <strong>General</strong>, isi nama server. Pada tab <strong>Connection</strong>, gunakan nilai berikut.</p>

| Properti            | Nilai                                  |
| ------------------- | -------------------------------------- |
| Host name/address   | host klaster dari tab **Settings**     |
| Port                | `5433`                                 |
| Maintenance database| `yugabyte`                             |
| Username            | `admin`                                |
| Password            | password yang dibuat saat membuat klaster |

<p align="justify">Pilih <strong>Save</strong>. Koneksi baru akan muncul pada panel kiri. Perluas <strong>Databases</strong> untuk memastikan database <code>yugabyte</code> tersedia. Jika koneksi gagal, periksa port <code>5433</code>, status klaster, dan pastikan IP allow list sudah aktif.</p>

---

<a id="lab-4"></a>

### Lab 4 - Membuka PSQL Tool

<p align="justify">Pilih koneksi klaster pada panel kiri, klik dua kali <strong>Databases</strong>, lalu pilih database <code>yugabyte</code>. Klik ikon <strong>PSQL Tool</strong> pada toolbar untuk membuka terminal psql yang terhubung ke klaster.</p>

<p align="justify">PSQL Tool mendukung perintah SQL sekaligus meta-command psql. Jalankan perintah berikut untuk melihat daftar database:</p>

```sql
\l
```

<p align="justify">Meta-command seperti <code>\l</code>, <code>\c</code>, <code>\i</code>, <code>\dt</code>, dan <code>\d</code> hanya dapat dijalankan pada PSQL Tool, bukan pada Query Tool biasa.</p>

---

<a id="lab-5"></a>

### Lab 5 - Mengunduh Script Northwind

<p align="justify">Dari halaman lab, unduh dua script yang akan dijalankan:</p>

- **`northwind_ddl.sql`** — membuat objek database Northwind.
- **`northwind_data.sql`** — mengisi tabel dengan data Northwind.

<p align="justify">Simpan kedua file pada folder yang mudah diakses, misalnya <code>C:\Users\LENOVO\Downloads</code>, dan catat lokasinya karena path tersebut akan digunakan pada perintah <code>\i</code>.</p>

---

<a id="lab-6"></a>

### Lab 6 - Membuat Database dan Memuat Data

<p align="justify">Pada PSQL Tool, buat database <code>northwind</code> agar objek Northwind berada dalam namespace tersendiri, lalu beralih ke database tersebut:</p>

```sql
CREATE DATABASE northwind;
\c northwind
```

<p align="justify">Jalankan script DDL dan DML dengan perintah <code>\i</code>. Gunakan <em>forward slash</em> pada path Windows dan apit path dengan tanda kutip:</p>

```sql
\i 'C:/Users/LENOVO/Downloads/northwind_ddl.sql'
\i 'C:/Users/LENOVO/Downloads/northwind_data.sql'
```

<blockquote>
  <p align="justify"><strong>Catatan:</strong> teks lab menuliskan perintah <code>\i</code> untuk <code>northwind_ddl.sql</code> sebanyak dua kali. Perintah kedua seharusnya menjalankan <code>northwind_data.sql</code> agar data Northwind ikut dimuat.</p>
</blockquote>

<p align="justify">Proses pemuatan data dapat memerlukan beberapa menit karena klaster berjalan sebagai <em>single-node container</em> dengan bandwidth terbatas. Selama menunggu prompt SQL kembali, buka tab <strong>Overview</strong> pada konsol untuk melihat metrik operasi klaster. Jangan menutup PSQL Tool atau membatalkan proses.</p>

<p align="justify">Setelah prompt kembali, buka tab <strong>Tables</strong> pada konsol dan pastikan seluruh <strong>14 tabel</strong> Northwind sudah terbentuk. YugabyteDB menggunakan istilah <em>namespace</em> untuk database pada YSQL dan keyspace pada YCQL.</p>

---

<a id="lab-7"></a>

### Lab 7 - Verifikasi Tabel dan Data

<p align="justify">Verifikasi pembuatan tabel juga dapat dilakukan langsung dari PSQL Tool:</p>

```sql
\d+
```

<p align="justify">Perintah tersebut menampilkan daftar relasi beserta tipe dan pemiliknya. Untuk memastikan data sudah termuat, jalankan query berikut:</p>

```sql
SELECT count(*) FROM orders;
SELECT customer_id, order_id, shipped_date FROM orders LIMIT 10;
```

<p align="justify">Dataset Northwind klasik berisi <strong>830 baris</strong> pada tabel <code>orders</code> dan <strong>91 baris</strong> pada tabel <code>customers</code>. Jumlah tersebut dapat berbeda apabila versi script yang disediakan course menggunakan dataset yang dimodifikasi.</p>

<p align="justify">Daftar tabel juga dapat diperiksa melalui query katalog:</p>

```sql
SELECT tablename
FROM pg_tables
WHERE schemaname = 'public'
ORDER BY tablename;
```

---

<a id="lab-8"></a>

### Lab 8 - Membuat Tabel promotions

<p align="justify">Latihan berikutnya adalah membuat tabel baru untuk menyimpan data promosi:</p>

```sql
CREATE TABLE promotions (
  promotion_id   serial PRIMARY KEY,
  supplier_id    int2 NOT NULL,
  promotion_name VARCHAR(50) NOT NULL,
  company_name   VARCHAR(40) NOT NULL,
  start_date     DATE NOT NULL,
  stop_date      DATE NOT NULL,
  created_on     DATE NOT NULL DEFAULT CURRENT_DATE
);
```

<p align="justify">Refresh panel explorer pgAdmin hingga tabel <code>promotions</code> muncul, lalu isi data berikut:</p>

```sql
INSERT INTO promotions (supplier_id, promotion_name, company_name, start_date, stop_date, created_on)
VALUES
  ('28', 'Buy One Get One Free', 'Gai pâturage', '1996-08-15', '1996-08-30', CURRENT_DATE),
  ('19', 'Free Shipping', 'New England Seafood Cannery', '1996-10-15', '1996-10-30', CURRENT_DATE),
  ('16', 'Free T-Shirt With Every Purchase', 'Bigfoot Breweries', '1996-12-15', '1996-12-30', CURRENT_DATE),
  ('20', '10% Off', 'Gula Malacca', '1996-11-15', '1996-11-30', CURRENT_DATE),
  ('8', '20% Off', 'Specialty Biscuits, Ltd.', '1996-09-15', '1996-09-30', CURRENT_DATE);

SELECT * FROM promotions;
```

<p align="justify">Query terakhir harus menampilkan <strong>5 baris</strong> data promosi.</p>

---

<a id="lab-9"></a>

### Lab 9 - Membuat Function count_rows_of_table

<p align="justify">Function berikut menghasilkan dan mengeksekusi query secara dinamis untuk menghitung jumlah baris pada tabel yang nama schema dan tabelnya diberikan sebagai argumen:</p>

```sql
CREATE FUNCTION count_rows_of_table (schema text, tablename text)
RETURNS integer
SECURITY invoker
LANGUAGE plpgsql
AS
$body$
DECLARE
  query_template CONSTANT text NOT NULL :=
    'select count(*) from "?schema"."?tablename"';

  query CONSTANT text NOT NULL :=
    replace(
      replace(query_template, '?schema', schema),
      '?tablename', tablename);

  result int NOT NULL := -1;
BEGIN
  EXECUTE query INTO result;
  RETURN result;
END;
$body$;
```

<p align="justify">Panggil function tersebut dengan nama database dan tabel yang akan dihitung:</p>

```sql
SELECT count_rows_of_table('northwind', 'customers');
```

<p align="justify">Hasil yang diharapkan adalah <strong>91</strong>, sesuai jumlah baris tabel <code>customers</code>.</p>

---

<a id="lab-10"></a>

### Lab 10 - Membuat Trigger Audit

<p align="justify">Trigger digunakan untuk menjalankan function secara otomatis ketika terjadi peristiwa tertentu pada tabel. Pada latihan ini, perubahan nama kontak pelanggan akan dicatat ke tabel <code>customer_audits</code>.</p>

<p align="justify">Buat tabel audit terlebih dahulu:</p>

```sql
CREATE TABLE customer_audits (
  id           INT GENERATED ALWAYS AS IDENTITY,
  customer_id  VARCHAR(40) NOT NULL,
  contact_name VARCHAR(40) NOT NULL,
  changed_on   TIMESTAMP(6) NOT NULL
);
```

<p align="justify">Selanjutnya buat function yang menyimpan nama lama ke tabel audit sebelum nilai pada tabel <code>customers</code> diperbarui:</p>

```sql
CREATE OR REPLACE FUNCTION log_name_changes()
RETURNS TRIGGER
LANGUAGE PLPGSQL
AS
$$
BEGIN
  IF NEW.contact_name <> OLD.contact_name THEN
    INSERT INTO customer_audits (customer_id, contact_name, changed_on)
    VALUES (OLD.customer_id, OLD.contact_name, now());
  END IF;

  RETURN NEW;
END;
$$;
```

<p align="justify">Ikat function tersebut ke tabel <code>customers</code> melalui trigger:</p>

```sql
CREATE TRIGGER contact_name_changes
BEFORE UPDATE
ON customers
FOR EACH ROW
EXECUTE PROCEDURE log_name_changes();
```

<p align="justify">Pada panel kiri pgAdmin, pilih tabel <code>customers</code> lalu buka <strong>Triggers</strong> untuk memastikan trigger <code>contact_name_changes</code> sudah terpasang. Function <code>log_name_changes</code> juga dapat dilihat pada daftar <strong>Trigger Functions</strong>.</p>

<p align="justify">Uji trigger dengan mengubah nama kontak Carl menjadi Mark:</p>

```sql
UPDATE customers
SET contact_name = 'Mark Jablonski'
WHERE contact_name = 'Karl Jablonski';

SELECT * FROM customer_audits;
```

<p align="justify">Tabel <code>customer_audits</code> harus menampilkan satu baris baru berisi <code>Karl Jablonski</code> beserta waktu perubahan. Jika hasilnya kosong, periksa kembali apakah trigger sudah terpasang dan apakah nilai <code>contact_name</code> yang diubah benar-benar berbeda.</p>

---

<a id="sertifikat"></a>

## 🏅 Sertifikat

<p align="justify">Setelah seluruh rangkaian praktik diselesaikan, kredensial <strong>YugabyteDB Fundamentals</strong> diterbitkan pada 6 Desember 2026 dan berlaku hingga 5 Desember 2028. Halaman kredensial menampilkan badge <strong>Administrator: Fundamentals</strong>, nama peserta, keterangan penyelesaian course, skill <strong>YugabyteDB</strong>, serta tanggal terbit dan masa berlaku.</p>

<p align="center">
  <img src="images/01_Certificate.png" width="700" alt="Halaman kredensial YugabyteDB Fundamentals">
  <br>
  <em>Gambar 1. Halaman kredensial <strong>YugabyteDB Fundamentals</strong>.</em>
</p>

### Tautan Kredensial

- **Verifikasi kredensial:** [credential.net](https://www.credential.net/5e5e6469-9c1e-44db-a1b4-1beadc35049c#acc.8S9yFu3L)
- **LinkedIn:** [https://lnkd.in/p/geam2mvP](https://lnkd.in/p/geam2mvP)

---

<a id="kesimpulan"></a>

## ✅ Kesimpulan

<p align="justify">Melalui sertifikasi ini, praktik mengakses YugabyteDB Managed dari klien lokal berhasil diselesaikan. Alamat IP komputer ditambahkan ke <em>IP allow list</em>, lalu pgAdmin 4 dihubungkan ke klaster melalui port <code>5433</code> dengan database <code>yugabyte</code> dan user <code>admin</code>. PSQL Tool digunakan untuk membuat database <code>northwind</code> dan memuat data dari script DDL serta DML. Verifikasi menunjukkan 14 tabel Northwind terbentuk dan data berhasil dimuat, dengan tabel <code>orders</code> berisi 830 baris. Latihan lanjutan berhasil membuat tabel <code>promotions</code> beserta 5 baris data, function <code>count_rows_of_table</code> yang mengembalikan nilai 91 untuk tabel <code>customers</code>, serta trigger <code>contact_name_changes</code> yang mencatat perubahan nama kontak ke tabel <code>customer_audits</code>. Dengan demikian, tujuan pembelajaran YugabyteDB Fundamentals telah tercapai.</p>
