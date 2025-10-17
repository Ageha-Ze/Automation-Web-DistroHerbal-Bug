# Automation Web DistroHerbal - Bug Tests

Repo ini berisi automation testing untuk website **DistroHerbal Indonesia** menggunakan **Python, Selenium, Pytest, dan Allure**. Tes difokuskan untuk mendeteksi bug pada homepage, menu, tombol Shop Now, footer links, dan halaman utama lainnya.

## Struktur Folder

```
Automation-Web-DistroHerbal-Bug/
├─ tests/
│  └─ test_case_cariBug.py       # Test utama
├─ utils/
│  └─ helpers.py                 # Fungsi bantu: scroll, screenshot, wait
├─ conftest.py                   # Fixture driver Selenium
├─ requirements.txt              # Library Python yang dibutuhkan
├─ pytest.ini                     # Konfigurasi pytest
├─ .gitignore
└─ README.md
```

## Instalasi

1. Clone repo:

```bash
git clone https://github.com/Ageha-Ze/Automation-Web-DistroHerbal-Bug.git
cd Automation-Web-DistroHerbal-Bug
```

2. Buat virtual environment (opsional tapi disarankan):

```bash
python -m venv venv
source venv/Scripts/activate   # Windows
# source venv/bin/activate     # Mac/Linux
```

3. Install requirements:

```bash
pip install -r requirements.txt
```

## Menjalankan Test

```bash
pytest
```

### Menjalankan dengan Allure

1. Jalankan test dengan Allure:

```bash
pytest --alluredir=reports/allure-results
```

2. Generate report Allure:

```bash
allure generate reports/allure-results -o reports/allure-report --clean
```

3. Buka report di browser:

```bash
allure open reports/allure-report
```

> Tip: Bisa juga langsung buka report setelah test:
>
> ```bash
> pytest --alluredir=reports/allure-results && allure serve reports/allure-results
> ```

## Bug yang Dicek

* Homepage Menus: Home, About Us, Products, Blog, Contact Us
* Shop Now Button: Harus mengarah ke halaman Shop / Produk
* Footer Links: Disclaimer, Privacy Policy, Delivery, Payment, Purchase Returns, Customer Care (tidak scroll ke top)
* About Us / Blog / Contact Us: Tidak menampilkan placeholder Lorem Ipsum
* Products Page: Produk tertentu muncul seperti Propolis Melia

## Notes

* Setiap bug otomatis diambil screenshot dan disimpan ke Allure report
* Semua interaksi menggunakan Selenium WebDriver
* Test sudah diatur untuk mengambil screenshot tiap elemen bermasalah

## Kontribusi

PR dan issues welcome. Harap pastikan sebelum submit, test berhasil dijalankan di environment lokal.

## Link Repo

[GitHub: Automation-Web-DistroHerbal-Bug](https://github.com/Ageha-Ze/Automation-Web-DistroHerbal-Bug.git)
