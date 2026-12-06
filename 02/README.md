# Sertifikat 02 — Introduction to YugabyteDB

<p align="justify">Laporan ini mendokumentasikan proses penyelesaian sertifikasi <strong>Introduction to YugabyteDB</strong> dari <strong>YugabyteDB University</strong>. Praktik sama seperti sertifikasi pada sertifikasi 01 yang mencakup pembuatan klaster YugabyteDB Managed, penyiapan node YugabyteDB lokal, pembuatan database dan tabel, pengisian data sampel, hingga verifikasi hasil melalui <code>ysqlsh</code>.</p>

## 📋 Informasi Sertifikasi

| Komponen       | Keterangan                                                                    |
| -------------- | ----------------------------------------------------------------------------- |
| Peserta        | Muhammad Rezky Ayyriel Ramadhan                                               |
| Penyelenggara  | YugabyteDB University                                                         |
| Topik          | Introduction to YugabyteDB                                                    |
| Level          | Practitioner                                                                  |
| Tanggal terbit | 6 Desember 2026                                                               |
| Berlaku hingga | 5 Desember 2028                                                               |
| ID Kredensial  | `1edaf42d-cdb7-408e-bff9-60911d599860`                                        |
| Verifikasi     | [credential.net](https://credential.net/1edaf42d-cdb7-408e-bff9-60911d599860) |

---

<a id="ringkasan"></a>

## 📌 Ringkasan

<p align="justify">Sertifikasi ini memperkenalkan konsep <strong>Distributed SQL</strong> melalui praktik langsung menggunakan YugabyteDB. Peserta membuat klaster <em>YugabyteDB Managed Free</em> di cloud, lalu menyiapkan node YugabyteDB lokal untuk menjalankan rangkaian skrip SQL. Praktik dilanjutkan dengan pembuatan database <code>ybu_demo</code>, pembuatan empat tabel relasional (<code>tbl_products</code>, <code>tbl_users</code>, <code>tbl_orders</code>, dan <code>tbl_reviews</code>), pengisian data sampel, serta verifikasi jumlah baris dan isi tabel menggunakan <code>ysqlsh</code>.</p>

---

<a id="tujuan"></a>

## 🎯 Tujuan Pembelajaran

Setelah menyelesaikan praktik ini, peserta mampu:

- Memahami konsep dasar Distributed SQL dan peran YugabyteDB di dalamnya.
- Membuat dan mengelola klaster YugabyteDB Managed melalui konsol cloud.
- Menjalankan node YugabyteDB lokal menggunakan perintah `yugabyted`.
- Membuat database, tabel, dan relasi data menggunakan SQL.
- Mengisi data sampel serta memverifikasi hasilnya melalui `ysqlsh`.

---

<a id="lingkungan"></a>

## 🧰 Prasyarat

Prasyarat yang perlu disiapkan:

- Akun YugabyteDB Managed (dapat mendaftar melalui LinkedIn, GitHub, Google, atau email).
- YugabyteDB yang sudah terpasang pada lingkungan Linux/WSL.
- Browser untuk mengakses konsol YugabyteDB Managed.

---

<a id="daftar-isi"></a>

## 🗂️ Daftar Isi

1. [Lab 1 — Registrasi Akun YugabyteDB Managed](#lab-1)
2. [Lab 2 — Membuat Klaster YugabyteDB Managed](#lab-2)
3. [Lab 3 — Menyiapkan Node YugabyteDB Lokal](#lab-3)
4. [Lab 4 — Menyiapkan Skrip SQL](#lab-4)
5. [Lab 5 — Mengisi Data Sampel](#lab-5)
6. [Lab 6 — Membuat Query Verifikasi](#lab-6)
7. [Lab 7 — Menjalankan Seluruh Skrip dan Memeriksa Hasil](#lab-7)
8. [Lab 8 — Menghentikan Node](#lab-8)
9. [Sertifikat](#sertifikat)
10. [Kesimpulan](#kesimpulan)

---

## ⏩ Langkah-Langkah Sertifikasi

<a id="lab-1"></a>

### Lab 1 — Registrasi Akun YugabyteDB Managed

<p align="justify">Kunjungi <a href="https://cloud.yugabyte.com/signup">https://cloud.yugabyte.com/signup</a> di tab browser baru. Jika sudah memiliki akun, pilih <strong>Log in</strong>. Jika belum, buat akun terlebih dahulu dengan memilih salah satu metode login yang tersedia, yaitu LinkedIn, GitHub, atau Google, maupun dengan memasukkan email dan password.</p>

<p align="center">
  <img src="images/01_Daftar_Akun.png" width="700" alt="Halaman pendaftaran akun YugabyteDB Managed">
  <br>
  <em>Gambar 1. Halaman pendaftaran akun YugabyteDB Managed.</em>
</p>

---

<a id="lab-2"></a>

### Lab 2 — Membuat Klaster YugabyteDB Managed

<p align="justify">Pada halaman <strong>Getting Started</strong>, pilih <strong>Create a free cluster</strong> untuk membuka wizard pembuatan klaster.</p>

<p align="center">
  <img src="images/02_Buat_Kluster.png" width="700" alt="Tombol Create a free cluster pada halaman Getting Started">
  <br>
  <em>Gambar 2. Tombol <strong>Create a free cluster</strong> pada halaman Getting Started.</em>
</p>

#### 2.1 Memilih Jenis Klaster

<p align="justify">Pilih <strong>YugabyteDB Managed Free</strong>, lalu pada bilah bawah pilih <strong>Next</strong>.</p>

<p align="center">
  <img src="images/03_Buat_Kluster.png" width="700" alt="Pemilihan jenis klaster YugabyteDB Managed Free">
  <br>
  <em>Gambar 3. Pemilihan jenis klaster <strong>YugabyteDB Managed Free</strong>.</em>
</p>

#### 2.2 Memilih Penyedia dan Nama Klaster

<p align="justify">Pilih penyedia cloud <strong>AWS</strong> atau <strong>GCP</strong>. Pada praktik ini digunakan penyedia <strong>AWS</strong> dengan nama klaster <code>cluster-1</code>.</p>

<p align="center">
  <img src="images/04_Pilih_Penyedia.png" width="700" alt="Pemilihan penyedia AWS dan nama klaster cluster-1">
  <br>
  <em>Gambar 4. Pemilihan penyedia <strong>AWS</strong> dan nama klaster <code>cluster-1</code>.</em>
</p>

#### 2.3 Memilih Region

<p align="justify">Pilih wilayah yang dekat dengan lokasi Anda, kemudian pilih <strong>Next</strong>.</p>

<p align="center">
  <img src="images/05_Pilih_Wilayah.png" width="700" alt="Pemilihan region penempatan klaster">
  <br>
  <em>Gambar 5. Pemilihan region penempatan klaster.</em>
</p>

#### 2.4 Mengatur Kredensial Database

<p align="justify">Pilih kredensial default atau atur kredensial sendiri yang akan digunakan untuk terhubung ke database YugabyteDB Managed.</p>

<p align="center">
  <img src="images/06_Pilih_Kredensial.png" width="700" alt="Pengaturan kredensial database">
  <br>
  <em>Gambar 6. Pengaturan kredensial database.</em>
</p>

#### 2.5 Membuat dan Mengunduh Kredensial Klaster

<p align="justify">Pilih <strong>Download credentials</strong> dan simpan kredensial pada lokasi yang aman, lalu pilih <strong>Create Cluster</strong>. Setelah proses selesai, akan muncul halaman detail klaster yang telah dibuat.</p>

<p align="center">
  <img src="images/07_Unduh_Kredensial.png" width="700" alt="Tombol unduh kredensial klaster">
  <br>
  <em>Gambar 7. Tombol unduh kredensial klaster.</em>
</p>

<p align="center">
  <img src="images/08_Create_Cluster.png" width="700" alt="Halaman detail klaster yang berhasil dibuat">
  <br>
  <em>Gambar 8. Halaman detail klaster yang berhasil dibuat.</em>
</p>

<p align="justify">Setelah klaster dibuat, buka dialog <strong>Connect to 'rw'</strong> pada halaman klaster, lalu unduh <em>CA certificate</em> yang diperlukan agar koneksi dapat menggunakan <code>sslmode=verify-full</code>. Simpan file CA tersebut bersama file kredensial klaster, misalnya <code>cluster-1 credentials.txt</code>, pada lokasi yang aman.</p>

<p align="center">
  <img src="images/09_Install_CA_Certificate.png" width="700" alt="Dialog Connect to 'rw' dengan tombol Download CA Cert dan contoh perintah koneksi">
  <br>
  <em>Gambar 9. Dialog <strong>Connect to 'rw'</strong> dengan tombol <strong>Download CA Cert</strong> dan contoh perintah koneksi.</em>
</p>

---

<a id="lab-3"></a>

### Lab 3 — Menyiapkan Node YugabyteDB Lokal

<p align="justify">Setelah klaster managed dibuat, jalankan node YugabyteDB lokal untuk keperluan praktik SQL. Naikkan batas <em>file descriptor</em> dan proses, kemudian jalankan <code>yugabyted start</code> dengan direktori basis data dan alamat advertise yang ditentukan.</p>

```bash
cd ~
ulimit -n 1048576
ulimit -u 12000
yugabyted start --base_dir=${HOME}/var/node1 --advertise_address=127.0.0.1
```

<p align="center">
  <img src="images/10_Menyalakan_Server.png" width="700" alt="Menjalankan node YugabyteDB lokal dengan yugabyted start">
  <br>
  <em>Gambar 10. Menjalankan node YugabyteDB lokal dengan <code>yugabyted start</code>.</em>
</p>

<p align="justify">Periksa status node untuk memastikan proses berjalan dengan baik.</p>

```bash
yugabyted status --base_dir=${HOME}/var/node1
```

<p align="center">
  <img src="images/11_Cek_Status.png" width="700" alt="Status node YugabyteDB setelah dijalankan">
  <br>
  <em>Gambar 11. Status node YugabyteDB setelah dijalankan.</em>
</p>

---

<a id="lab-4"></a>

### Lab 4 — Menyiapkan Skrip SQL

<p align="justify">Pindah ke direktori kerja, lalu siapkan folder <code>sql</code> sebagai tempat penyimpanan seluruh skrip SQL yang akan dijalankan.</p>

```bash
cd /mnt/c/Users/LENOVO/Desktop/Praktik10
mkdir -p sql
```

<p align="center">
  <img src="images/12_Buat_File_Skrip_SQL.png" width="700" alt="Berpindah ke direktori kerja Praktik10">
  <br>
  <em>Gambar 12. Berpindah ke direktori kerja <code>Praktik10</code>.</em>
</p>

#### 4.1 Skrip Pembuatan Database

<p align="justify">Buat skrip <code>sql/01_create_database.sql</code> yang menghapus database <code>ybu_demo</code> bila sudah ada, lalu membuatnya kembali dan beralih ke database tersebut.</p>

```bash
cat << 'EOF' > sql/01_create_database.sql
DROP DATABASE IF EXISTS ybu_demo;
CREATE DATABASE ybu_demo;
\c ybu_demo;
EOF
```

<p align="center">
  <img src="images/13_Buat_Basis_Data.png" width="700" alt="Skrip pembuatan database ybu_demo">
  <br>
  <em>Gambar 13. Skrip pembuatan database <code>ybu_demo</code>.</em>
</p>

#### 4.2 Skrip Pembuatan Tabel

<p align="justify">Buat skrip <code>sql/02_create_tables.sql</code> untuk membuat empat tabel, yaitu <code>tbl_products</code>, <code>tbl_users</code>, <code>tbl_orders</code>, dan <code>tbl_reviews</code>. Skrip diakhiri dengan perintah <code>\d</code> dan <code>\di</code> untuk menampilkan daftar tabel serta indeks.</p>

```bash
cat << 'EOF' > sql/02_create_tables.sql
CREATE TABLE tbl_products (
  id         bigserial PRIMARY KEY,
  created_at timestamp,
  category   text,
  ean        text,
  price      float,
  quantity   int default(5000),
  rating     float,
  title      text,
  vendor     text
);

CREATE TABLE tbl_users (
  id         bigserial PRIMARY KEY,
  created_at timestamp,
  name       text,
  email      text,
  address    text,
  city       text,
  state      text,
  zip        text,
  birth_date text,
  latitude   float,
  longitude  float,
  password   text,
  source     text
);

CREATE TABLE tbl_orders (
  id         bigserial PRIMARY KEY,
  created_at timestamp,
  user_id    bigint,
  product_id bigint,
  discount   float,
  quantity   int,
  subtotal   float,
  tax        float,
  total      float
);

CREATE TABLE tbl_reviews (
  id         bigserial PRIMARY KEY,
  created_at timestamp,
  reviewer   text,
  product_id bigint,
  rating     int,
  body       text
);

\d
\di
EOF
```

<p align="center">
  <img src="images/14_Buat_Empat_Tabel.png" width="700" alt="Skrip pembuatan empat tabel">
  <br>
  <em>Gambar 14. Skrip pembuatan empat tabel.</em>
</p>

---

<a id="lab-5"></a>

### Lab 5 — Mengisi Data Sampel

<p align="justify">Seluruh data sampel disimpan dalam satu file, yaitu <code>sql/03_insert_data.sql</code>. Buat file tersebut melalui blok pertama, kemudian tambahkan data tabel berikutnya secara berurutan menggunakan operator <code>&gt;&gt;</code> agar isi file tidak tertimpa.</p>

#### 5.1 Data tbl_products

<p align="justify">Masukkan 15 baris data ke tabel <code>tbl_products</code> sebagai berikut.</p>

```bash
cat << 'EOF' > sql/03_insert_data.sql
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (1,'Gizmo','2017-07-19T19:44:56.582Z',1018947080336,29.463261130679875,4.6,'Rustic Paper Wallet','Swaniawski, Casper and Hilll');
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (2,'Doohickey','2019-04-11T08:49:35.932Z',7663515285824,70.07989613071763,0.0,'Small Marble Shoes','Balistreri-Ankunding');
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (3,'Doohickey','2018-09-08T22:03:20.239Z',4966277046676,35.38874881539054,4.0,'Synergistic Granite Chair','Murray, Watsica and Wunsch');
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (4,'Doohickey','2018-03-06T02:53:09.937Z',4134502155718,73.9917800854834,3.0,'Enormous Aluminum Shirt','Regan Bradtke and Sons');
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (5,'Gadget','2016-10-03T01:47:39.147Z',5499736705597,82.745097680356,4.0,'Enormous Marble Wallet','Price, Schultz and Daniel');
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (6,'Doohickey','2017-03-29T05:43:40.150Z',2293343551454,64.9574710229587,3.8,'Small Marble Hat','Nolan-Wolff');
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (7,'Doohickey','2017-06-03T03:07:28.061Z',0157967025871,98.8193384368194,4.3,'Aerodynamic Linen Coat','Little-Pagac');
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (8,'Doohickey','2018-04-30T15:03:53.193Z',1078766578568,65.8921569329305,4.1,'Enormous Steel Watch','Senger-Stamm');
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (9,'Widget','2019-02-07T08:26:25.647Z',7217466997444,58.3131209826137,4.2,'Practical Bronze Computer','Keely Stehr Group');
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (10,'Gizmo','2017-01-09T09:51:20.352Z',1807963902339,31.7862188085793,4.3,'Mediocre Wooden Table','Larson, Pfeffer and Klocko');
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (11,'Gadget','2018-05-28T08:02:54.482Z',3642408008706,88.3045327661709,0.0,'Ergonomic Silk Coat','Upton, Kovacek and Halvorson');
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (12,'Gizmo','2017-11-12T14:51:16.221Z',9482467478850,77.3428505412217,4.4,'Sleek Paper Toucan','Mueller-Dare');
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (13,'Gizmo','2016-05-24T23:09:46.392Z',0399569209871,75.086169270371,0.0,'Synergistic Steel Chair','Mr. Tanya Stracke and Sons');
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (14,'Widget','2017-12-31T14:41:56.870Z',8833419218504,25.0987635271891,4.0,'Awesome Concrete Shoes','McClure-Lockman');
INSERT INTO tbl_products (id, category, created_at, ean, price, rating, title, vendor) VALUES (15,'Widget','2016-09-08T14:42:57.264Z',5881647583898,25.0987635271891,4.0,'Aerodynamic Paper Computer','Friesen-Anderson');
EOF
```

<p align="center">
  <img src="images/15_TBL_PRODUCTS.png" width="700" alt="Data yang dimasukkan ke tabel tbl_products">
  <br>
  <em>Gambar 15. Data yang dimasukkan ke tabel <code>tbl_products</code>.</em>
</p>

#### 5.2 Data tbl_users

<p align="justify">Tambahkan 15 baris data ke tabel <code>tbl_users</code>.</p>

```bash
cat << 'EOF' >> sql/03_insert_data.sql
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2017-10-07T01:34:35.462Z','Twitter','Hudson Borer','Wood River','1986-12-12',40.71314890000001,68883,'ccca881f-3e4b-4e5c-8336-354103604af6',1,-98.5259864,'9611-9809 West Rosedale Road','NE','borer-hudson@yahoo.com');
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2018-04-09T12:10:05.167Z','Affiliate','Domenica Williamson','Searsboro','1967-06-10',41.5813224,50242,'eafc45bf-cf8e-4c96-ab35-ce44d0021597',2,-92.6991321,'101 4th Street','IA','williamson-domenica@yahoo.com');
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2017-06-27T06:06:20.625Z','Facebook','Lina Heaney','Sandstone','1961-12-18',46.11973039999999,55072,'36f67891-34e5-4439-a8a4-2d9246775ff8',3,-92.8416108,'29494 Anderson Drive','MN','lina.heaney@yahoo.com');
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2019-02-21T13:59:15.348Z','Google','Arnold Adams','Rye','1992-08-12',37.9202933,81069,'537a727b-7525-44a3-99c8-8fdc488fbf02',4,-104.9726909,'2-7900 Cuerno Verde Road','CO','adams.arnold@gmail.com');
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2017-09-05T03:36:44.811Z','Twitter','Dominique Leffler','Beaver Dams','1974-04-20',42.348954,14812,'6a802b6c-4da8-4881-9ca6-4f69085c7c14',5,-77.056681,'761 Fish Hill Road','NY','leffler.dominique@hotmail.com');
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2016-09-22T10:08:29.599Z','Google','Rene Muller','Morse','1983-03-27',30.1514772,70559,'760495fb-9c38-4351-a6ee-4743d10d345e',6,-92.4861786,'1243 West Whitney Street','LA','rene.muller@gmail.com');
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2018-05-24T06:18:20.069Z','Facebook','Roselyn Bosco','Leakesville','1996-01-19',31.2341055,39451,'43adf4af-055b-4a39-bc06-489fb0ffcf40',7,-88.5856948,'630 Coaker Road','MS','bosco.roselyn@hotmail.com');
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2017-08-18T02:55:11.873Z','Facebook','Aracely Jenkins','Pittsburg','1973-06-05',37.43472089999999,66762,'6bb01b7f-6426-47d3-bfca-95dcc42b8b27',8,-94.6426865,'1167 East 570th Avenue','KS','aracely.jenkins@gmail.com');
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2018-10-13T23:52:56.176Z','Twitter','Anais Ward','Ida Grove','1999-10-16',42.29790209999999,51445,'a3de5208-2f2f-4c81-9fe7-8d254bd5095d',9,-95.4673587,'5816-5894 280th Street','IA','ward.anais@gmail.com');
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2018-08-16T12:16:30.307Z','Google','Tressa White','Upper Sandusky','1968-01-13',40.8006673,43351,'81052233-b32e-43cb-9505-700dbd8d3fca',10,-83.2838391,'13081-13217 Main Street','OH','white.tressa@yahoo.com');
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2018-03-19T07:17:22.759Z','Facebook','Lolita Schaefer','Pilot Mound','1982-08-20',42.1394217,50223,'ceddd766-924b-4856-9dcb-a15b4c1b154c',11,-93.982366,'495 Juniper Road','IA','schaefer-lolita@hotmail.com');
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2018-06-27T17:25:24.344Z','Facebook','Ciara Larson','Florence','1982-12-16',44.9564152,57235,'eb925d11-ea2f-41fb-a490-72b7c2b24dc0',12,-97.2287266,'16701-16743 449th Avenue','SD','ciara-larson@hotmail.com');
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2017-09-21T16:21:06.408Z','Facebook','Mustafa Thiel','Santa Ysabel','1963-07-20',33.08172,92070,'bb85c7fa-4314-4e41-a060-7d0159f16931',13,-116.661853,'2993 Hoskings Ranch Road','CA','mustafa.thiel@hotmail.com');
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2018-06-17T23:29:39.271Z','Facebook','Lavonne Senger','Chico','1963-09-22',39.6485802,95928,'8beebcc9-a376-447a-812f-7544fdc52ec7',14,-121.9343322,'3964 Chico River Road','CA','senger.lavonne@yahoo.com');
INSERT INTO tbl_users (created_at,source,name,city,birth_date,latitude,zip,password,id,longitude,address,state,email) VALUES ('2018-12-20T17:50:32.296Z','Twitter','Bertrand Romaguera','El Paso','2000-02-14',35.1080351,72045,'2734ae7a-aa25-4907-9d2e-a6992750db60',15,-92.0101859,'258 Opal Road','AR','romaguera.bertrand@gmail.com');
EOF
```

<p align="center">
  <img src="images/16_TBL_USERS.png" width="700" alt="Data yang dimasukkan ke tabel tbl_users">
  <br>
  <em>Gambar 16. Data yang dimasukkan ke tabel <code>tbl_users</code>.</em>
</p>

#### 5.3 Data tbl_orders

<p align="justify">Tambahkan 15 baris data ke tabel <code>tbl_orders</code>.</p>

```bash
cat << 'EOF' >> sql/03_insert_data.sql
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (9,'2017-05-03T16:00:54.923Z',3.594742155259162,184,3,77.3982748679465,4.26,81.6742695904106,1);
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (13,'2019-04-06T01:04:43.973Z',2.1173410336074987,70,2,57.493003808959784,3.95,61.42339339833593,3);
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (21,'2018-05-02T03:57:22.388Z',NULL,94,5,109.21864156655383,7.51,116.62982729669602,3);
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (22,'2019-12-12T21:32:01.533Z',6.752650070439861,10,1,47.6793282102869,1.38,49.056071014283766,4);
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (23,'2019-06-02T11:33:15.096Z',NULL,85,5,54.90104734428525,1.59,56.5115886738793,4);
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (26,'2018-06-20T02:18:00.254Z',NULL,40,5,99.66240044231697,3.99,103.57613671689575,5);
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (27,'2019-04-28T07:01:15.932Z',NULL,14,2,37.648145389078365,1.51,39.11528698753412,6);
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (42,'2019-11-16T08:11:08.666Z',NULL,145,3,61.1983004605443,4.28,65.5559297559252,7);
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (43,'2019-11-03T20:24:38.219Z',NULL,193,3,50.38077396807232,3.27,53.70507001111754,8);
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (44,'2017-10-01T14:47:29.444Z',NULL,101,6,93.21658710786936,6.06,99.33443001127412,8);
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (53,'2018-09-15T13:06:14.139Z',NULL,79,3,41.616917284159726,2.5,44.22580561704055,9);
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (54,'2018-10-26T20:41:23.428Z',7.63762060148704,68,4,115.24343882309758,6.63,122.11637851493803,10);
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (74,'2020-02-20T00:36:30.807Z',1.8457579767720553,154,1,81.87529553312261,3.28,85.41374069109672,12);
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (75,'2017-04-10T23:33:10.082Z',NULL,13,2,75.0861692740371,3,77.95866140384386,12);
INSERT INTO tbl_orders (id,created_at,discount,product_id,quantity,subtotal,tax,total,user_id) VALUES (76,'2016-12-19T19:40:17.782Z',NULL,185,2,26.384667225677738,1.72,28.098902628941254,15);
EOF
```

<p align="center">
  <img src="images/17_TBL_ORDERS.png" width="700" alt="Data yang dimasukkan ke tabel tbl_orders">
  <br>
  <em>Gambar 17. Data yang dimasukkan ke tabel <code>tbl_orders</code>.</em>
</p>

#### 5.4 Data tbl_reviews

<p align="justify">Tambahkan 15 baris data ke tabel <code>tbl_reviews</code>.</p>

```bash
cat << 'EOF' >> sql/03_insert_data.sql
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (1,'Ad perspiciatis quis et consectetur. Laboriosam fuga voluptas ut et modi ipsum. Odio et eum numquam eos nisi. Assumenda aut magnam libero maiores nobis vel beatae officia.','2018-05-15T20:25:48.517Z',1,5,'christ');
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (2,'Reprehenderit non error architecto consequatur tempore temporibus. Voluptate ut accusantium quae est. Aut sit quidem nihil maxime dolores molestias. Enim vel optio est fugiat vitae cumque ut. Maiores laborum rerum quidem voluptate rerum.','2019-08-07T13:50:33.401Z',1,4,'xavier');
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (3,'In aut numquam labore fuga. Et tempora sit et mollitia aut ullam et repellat. Aliquam sint tenetur culpa eius tenetur. Molestias ipsa est ut quisquam hic necessitatibus. Molestias maiores vero nesciunt.','2018-03-30T00:28:45.192Z',1,5,'cameron.nitzsche');
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (4,'Est accusamus provident non animi labore minus aut mollitia. Officiis voluptatem quo dolorem sunt qui ipsum nobis totam. Et qui et qui quia ipsa ipsam minima.','2017-11-13T22:29:12.121Z',1,4,'barbara-shields');
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (5,'Id sed sint corrupti molestias ad alias aut in. Nihil debitis ipsum repellendus voluptatem facere. Fugiat fugiat necessitatibus nobis hic.','2017-11-19T07:08:54.771Z',1,5,'clement');
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (6,'Omnis pariatur autem adipisci eligendi. Eos aut accusantium dolorem et. Numquam vero debitis id provident odit doloremque enim.','2018-02-11T03:05:17.346Z',1,5,'jaunita');
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (7,'Non unde voluptate nam quo. Quibusdam vero doloremque ut voluptas. Sequi commodi voluptatem vero debitis velit in. Quis dolores id qui aut voluptatibus. Magnam laborum sunt sit saepe reprehenderit.','2020-01-31T12:35:59.147Z',1,5,'perry.ruecker');
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (8,'Quia ullam qui quae distinctio non nostrum laboriosam. Voluptatum velit et est dolore corporis sed. Dolore quia non illum quia omnis laudantium tempore.','2019-12-10T16:16:36.999Z',1,4,'cristina.balistreri');
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (9,'Quo sed optio cum. Et officiis cumque quis. Facere unde porro sit voluptatem nulla incidunt. Rerum accusantium aut consequatur quae. Rerum ut eligendi vel repudiandae voluptates.','2019-11-06T10:43:14.868Z',3,4,'wilma-muller');
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (10,'Est consectetur impedit sit. Distinctio corrupti ut magni provident recusandae aliquam qui error. Omnis et debitis pariatur doloribus quia blanditiis eaque. Voluptates ut eum minus quasi alias. Officiis nostrum facilis possimus.','2019-02-13T17:37:35.244Z',3,4,'herman-marquardt');
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (11,'Blanditiis sequi reprehenderit nesciunt eos numquam a alias quibusdam. Et alias dolor vel. Non enim corporis magni dolorem voluptatem laudantium sit.','2018-10-22T23:12:30.534Z',3,4,'carolyne');
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (12,'Sint sed et libero excepturi aut. Nihil tempora reprehenderit et et harum consectetur alias voluptatum. Sed et consequatur quibusdam natus nihil non illum.','2018-11-26T23:42:48.594Z',3,4,'ralph-klocko');
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (13,'Enim consequatur voluptas temporibus iusto optio. Nihil et ea iste autem est. Accusamus sint corporis ullam.','2019-06-21T07:29:55.724Z',3,4,'gerry');
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (14,'Placeat non inventore odit. Illum ullam rerum cum corrupti maiores. Nihil sequi molestias dolore explicabo doloremque nobis omnis. Saepe id voluptatem ut nemo. Commodi laborum qui amet hic rerum omnis iste.','2019-03-26T21:16:27.557Z',3,4,'lula-pouros');
INSERT INTO tbl_reviews (id,body,created_at,product_id,rating,reviewer) VALUES (15,'Minus minima ea fugit vero consectetur. Voluptatibus dignissimos quibusdam alias quam eos deserunt maxime. Dolorem exercitationem ex nobis et esse odit accusamus voluptatum.','2019-11-30T07:00:39.059Z',3,4,'jalon.pagac');
EOF
```

<p align="center">
  <img src="images/18_TBL_REVIEWS.png" width="700" alt="Data yang dimasukkan ke tabel tbl_reviews">
  <br>
  <em>Gambar 18. Data yang dimasukkan ke tabel <code>tbl_reviews</code>.</em>
</p>

---

<a id="lab-6"></a>

### Lab 6 — Membuat Query Verifikasi

<p align="justify">Buat skrip <code>sql/04_verification_queries.sql</code> untuk menghitung jumlah baris pada setiap tabel dan menampilkan sebagian data produk sebagai bahan verifikasi.</p>

```bash
cat << 'EOF' > sql/04_verification_queries.sql
SELECT count(*) AS total_products FROM tbl_products;
SELECT count(*) AS total_users FROM tbl_users;
SELECT count(*) AS total_orders FROM tbl_orders;
SELECT count(*) AS total_reviews FROM tbl_reviews;

SELECT id, category, title, price FROM tbl_products;
EOF
```

<p align="center">
  <img src="images/19_Jalankan_Query.png" width="700" alt="Skrip query verifikasi">
  <br>
  <em>Gambar 19. Skrip query verifikasi.</em>
</p>

---

<a id="lab-7"></a>

### Lab 7 — Menjalankan Seluruh Skrip dan Memeriksa Hasil

<p align="justify">Jalankan seluruh skrip SQL ke node YugabyteDB lokal menggunakan <code>ysqlsh</code> pada host <code>127.0.0.1</code>, port <code>5433</code>, dan user <code>yugabyte</code>. Skrip dijalankan secara berurutan, dimulai dari pembuatan database hingga query verifikasi.</p>

```bash
ysqlsh -h 127.0.0.1 -p 5433 -U yugabyte -f sql/01_create_database.sql
ysqlsh -h 127.0.0.1 -p 5433 -U yugabyte -d ybu_demo -f sql/02_create_tables.sql
ysqlsh -h 127.0.0.1 -p 5433 -U yugabyte -d ybu_demo -f sql/03_insert_data.sql
ysqlsh -h 127.0.0.1 -p 5433 -U yugabyte -d ybu_demo -f sql/04_verification_queries.sql
```

<p align="justify">Setelah seluruh skrip dijalankan, lakukan verifikasi terpisah pada konsol YugabyteDB Managed. Klaster <code>cluster-1</code> berstatus aktif dengan engine PostgreSQL, satu branch, satu endpoint, serta region <code>us-west-2</code>. Pemeriksaan ini memastikan klaster Managed berhasil dibuat, sedangkan skrip SQL di atas dijalankan pada node lokal. Untuk menjalankan skrip yang sama pada klaster Managed, gunakan perintah koneksi <code>psql</code> beserta CA certificate seperti pada Gambar 9.</p>

<p align="center">
  <img src="images/20_Hasil_Cluster.png" width="700" alt="Daftar klaster pada konsol YugabyteDB Managed">
  <br>
  <em>Gambar 20. Daftar klaster pada konsol YugabyteDB Managed.</em>
</p>

<p align="center">
  <img src="images/21_Hasil_Cluster.png" width="700" alt="Detail klaster cluster-1 dengan penyedia AWS dan region us-west-2">
  <br>
  <em>Gambar 21. Detail klaster <code>cluster-1</code> dengan penyedia AWS dan region <code>us-west-2</code>.</em>
</p>

<p align="justify">Halaman <strong>Tasks</strong> menunjukkan bahwa proses <em>Create cluster</em> dan <em>Provision compute</em> telah berhasil (<em>Succeeded</em>).</p>

<p align="center">
  <img src="images/22_Cek_Status.png" width="700" alt="Status tugas pembuatan klaster berhasil">
  <br>
  <em>Gambar 22. Status tugas pembuatan klaster berhasil.</em>
</p>

---

<a id="lab-8"></a>

### Lab 8 — Menghentikan Node

<p align="justify">Setelah seluruh pengujian selesai, hentikan node YugabyteDB lokal agar sumber daya tidak terus digunakan.</p>

```bash
yugabyted stop --base_dir=${HOME}/var/node1
```

<p align="center">
  <img src="images/23_Menghentikan_Node.png" width="700" alt="Node YugabyteDB dihentikan">
  <br>
  <em>Gambar 23. Node YugabyteDB dihentikan.</em>
</p>

---

<a id="sertifikat"></a>

## 🏅 Sertifikat

<p align="justify">Setelah seluruh rangkaian praktik dan ujian diselesaikan, sertifikat dapat diakses melalui halaman <strong>My Certificates</strong> pada akun YugabyteDB University. Sertifikat yang diperoleh adalah <strong>Practitioner: Introduction to YugabyteDB</strong>, diterbitkan pada 4 Desember 2026 dan berlaku hingga 3 Desember 2028.</p>

<p align="center">
  <img src="images/24_Certificate.png" width="700" alt="Sertifikat Practitioner Introduction to YugabyteDB">
  <br>
  <em>Gambar 24. Sertifikat <strong>Practitioner: Introduction to YugabyteDB</strong>.</em>
</p>

<p align="justify">Kredensial dapat diverifikasi melalui Accredible. Halaman verifikasi menegaskan bahwa sertifikat diterbitkan oleh Yugabyte University, pemilik kredensial telah terverifikasi, dan status kredensial dinyatakan <strong>VERIFIED</strong>.</p>

<p align="center">
  <img src="images/25_Credential_Verification.png" width="700" alt="Verifikasi kredensial pada Accredible">
  <br>
  <em>Gambar 25. Verifikasi kredensial pada Accredible.</em>
</p>

### Tautan Kredensial

- **Verifikasi kredensial:** [credential.net](https://www.credential.net/1edaf42d-cdb7-408e-bff9-60911d599860#acc.WZr05XSR)
- **LinkedIn:** [https://lnkd.in/p/g8DBTegJ](https://lnkd.in/p/g8DBTegJ)

---

<a id="kesimpulan"></a>

## ✅ Kesimpulan

<p align="justify">Melalui sertifikasi ini, praktik pembuatan klaster distributed SQL berhasil diselesaikan. Klaster <code>cluster-1</code> berhasil dibuat pada YugabyteDB Managed dengan penyedia AWS, sementara node lokal dijalankan menggunakan <code>yugabyted</code>. Database <code>ybu_demo</code> beserta empat tabel (<code>tbl_products</code>, <code>tbl_users</code>, <code>tbl_orders</code>, dan <code>tbl_reviews</code>) berhasil dibuat dan diisi dengan data sampel. Seluruh skrip berjalan melalui <code>ysqlsh</code>, dan hasil verifikasi menunjukkan data tersimpan dengan baik. Dengan demikian, tujuan pembelajaran untuk memahami alur dasar Distributed SQL menggunakan YugabyteDB telah tercapai.</p>
