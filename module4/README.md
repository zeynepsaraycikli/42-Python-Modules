# Data Archivist: Digital Preservation in the Cyber Archives (Module 4)

Bu proje, Python'da dosya işlemleri (`file I/O`), veri akışları (`streams`) ve güvenli kaynak yönetimi (`context manager - with statement`) konularını kademeli olarak öğretmek amacıyla tasarlanmış 4 alıştırmadan (`ex0`, `ex1`, `ex2`, `ex3`) oluşmaktadır.

Tüm kodlar **Python 3.10+** uyumlu olup, **PEP 8 (flake8)** standartlarına tam uygun ve **mypy** uyumlu tip belirteçleri (`type hints`) ile yazılmıştır.

---

## 📂 Proje Yapısı

```
module4/
├── README.md
├── ex0/
│   └── ft_ancient_text.py
├── ex1/
│   └── ft_archive_creation.py
├── ex2/
│   └── ft_stream_management.py
└── ex3/
    └── ft_vault_security.py
```

---

## 🛠️ Alıştırmalar ve Öğretilen Kavramlar

### Exercise 0: Ancient Text Recovery (`ex0/ft_ancient_text.py`)
- **Amaç:** Temel dosya okuma (`open()`, `read()`, `close()`) ve hata yakalama (`try...except`).
- **Kurallar:** Bu aşamada henüz `with` ifadesi **kullanılmamaktadır**. Dosya elle `f.close()` ile kapatılmalıdır.
- **Kavram:** `open(file, 'r')` çağrıldığında dönen nesnenin türü bir `TextIOWrapper` (tip belirteci olarak `typing.IO[str]`) nesnesidir.
- **Çalıştırma:**
  ```bash
  python3 ex0/ft_ancient_text.py <dosya_yolu>
  ```
- **Örnek Çıktı:**
  ```
  === Cyber Archives Recovery ===
  Accessing file 'ancient_fragment.txt'
  ---
  [FRAGMENT 001] Digital preservation protocols established 2087
  ---
  File 'ancient_fragment.txt' closed.
  ```

---

### Exercise 1: Archive Creation (`ex1/ft_archive_creation.py`)
- **Amaç:** Dosya yazma (`open(..., 'w')`, `write()`) ve kullanıcı girdisi alma (`input()`).
- **İşleyiş:** Kaynak dosyadaki metni okur, her satırın sonuna arşivleme formatı olan `#` karakterini ekler (`Transform data`), kullanıcıdan yeni bir dosya adı ister ve girilen dosyaya içeriği kaydeder (veya boş bırakılırsa kaydetmez).
- **Çalıştırma:**
  ```bash
  python3 ex1/ft_archive_creation.py <dosya_yolu>
  ```

---

### Exercise 2: Stream Management (`ex2/ft_stream_management.py`)
- **Amaç:** Standart akışları (`sys.stdin`, `sys.stdout`, `sys.stderr`) yönetmek.
- **İşleyiş:**
  - Hata mesajları standart çıktı (`stdout`) yerine doğrudan hata akışına (`sys.stderr`) `[STDERR]` ön eki ile yazdırılır.
  - Kullanıcı girdisi `input()` yerine `sys.stdin.readline()` kullanılarak okunur ve `sys.stdout.flush()` ile tampon boşaltılır.
- **Çalıştırma:**
  ```bash
  python3 ex2/ft_stream_management.py <dosya_yolu>
  ```

---

### Exercise 3: Vault Security (`ex3/ft_vault_security.py`)
- **Amaç:** Güvenli kaynak yönetimi ve context manager (`with` statement) kullanımı.
- **İşleyiş:** 
  `secure_archive(file_name, action="read", content="")` fonksiyonunu uygular.
  - Dosyaları `with open(...) as f:` kalıbı ile açar; böylece bir hata veya istisna oluşsa bile dosya tanımlayıcısı sistem tarafından otomatik olarak güvenle kapatılır.
  - Dönüş değeri olarak başarı durumunu ve sonucu temsil eden bir demet (`tuple[bool, str]`) döner: `(True, content)` veya `(False, error_message)`.
- **Çalıştırma:**
  ```bash
  python3 ex3/ft_vault_security.py
  ```

---

## 🔍 Kod Standartları ve Tip Denetimi

Proje genel kurallara sıkı sıkıya bağlıdır:
1. **Flake8 Uyumlu:** Satır uzunlukları 79 karakteri aşmaz, gereksiz boşluklar ve importlar temizlenmiştir.
2. **Type Hints (mypy):** Tüm fonksiyon parametreleri ve dönüş tipleri belirtilmiştir.
3. **With Kuralı:** Subject kuralları gereği `with` ifadesi `ex0`, `ex1`, `ex2`'de kullanılmamış; sadece `ex3` içerisinde kullanılmıştır.
