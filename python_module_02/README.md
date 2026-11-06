# Garden Guardian - Data Engineering for Smart Agriculture

Resilient and fault-tolerant data pipelines for smart agriculture systems, developed in accordance with Python 3.10+ standards, strict typing, and defensive programming principles.

---

## 📋 Proje Genel Bakışı (Overview)

Akıllı tarım ve sera otomasyonlarında sıcaklık, nem, toprak pH'ı gibi sensör verileri sürekli bir akış halinde gelir. Ancak sahadaki donanım arızaları, ağ kopmaları veya hatalı kullanıcı girişleri gibi durumlarda sistemlerin çökmemesi (**fault-tolerant**) ve veri tutarlılığını koruması gerekir.

**Garden Guardian** projesi, Python'un istisna yönetimi (`try`, `except`, `raise`, `finally`), özel hata türleri hiyerarşisi ve kaynak temizliği yeteneklerini kullanarak tarımsal veri mühendisliği standartlarında dayanıklı sistemler kurmayı öğretir.

---

## 🗂️ Dizin ve Dosya Yapısı

```
garden_guardian/
├── README.md
├── ex0/
│   └── ft_first_exception.py       # Temel veri doğrulama ve hata yakalama
├── ex1/
│   └── ft_raise_exception.py       # Sınır kontrolleri ve özel istisna fırlatma
├── ex2/
│   └── ft_different_errors.py      # Farklı hata türlerini (ValueError, ZeroDivisionError, vb.) yakalama
├── ex3/
│   └── ft_custom_errors.py         # Özel tarımsal hata sınıfları hiyerarşisi
└── ex4/
│   └── ft_finally_block.py         # Kritik kaynakların her koşulda temizlenmesi (finally)
```

---

## 🌿 Egzersiz Detayları ve Kod İncelemesi

### Exercise 0: Agricultural Data Validation (`ex0/ft_first_exception.py`)
- **Amaç:** Sahadan gelen sıcaklık verisini güvenli bir şekilde tam sayıya (`int`) dönüştürmek, bozuk veri geldiğinde programın çökmesini engelleyip durumu loglamak.
- **Kullanılan Yapılar:** `try...except Exception as e`, `int()`.
- **Çalıştırma:**
  ```bash
  python3 ex0/ft_first_exception.py
  ```
- **Örnek Çıktı:**
  ```text
  === Garden Temperature ===
  Input data is '25'
  Temperature is now 25°C
  Input data is 'abc'
  Caught input_temperature error: invalid literal for int() with base 10: 'abc'
  All tests completed - program didn't crash!
  ```

---

### Exercise 1: Agricultural Data Validation Pipeline (`ex1/ft_raise_exception.py`)
- **Amaç:** Sayısal veri doğru olsa bile bitkilerin yaşamsal tolerans sınırlarını (0°C ile 40°C arası) denetlemek. Tolerans dışındaki değerlerde `raise ValueError(...)` ile hata fırlatmak.
- **Kullanılan Yapılar:** `raise ValueError(...)`, sınır kontrolü (`temp < 0` / `temp > 40`).
- **Çalıştırma:**
  ```bash
  python3 ex1/ft_raise_exception.py
  ```
- **Örnek Çıktı:**
  ```text
  === Garden Temperature Checker ===
  Input data is '25'
  Temperature is now 25°C
  Input data is 'abc'
  Caught input_temperature error: invalid literal for int() with base 10: 'abc'
  Input data is '100'
  Caught input_temperature error: 100°C is too hot for plants (max 40°C)
  Input data is '-50'
  Caught input_temperature error: -50°C is too cold for plants (min 0°C)
  All tests completed - program didn't crash!
  ```

---

### Exercise 2: Different Types of Problems (`ex2/ft_different_errors.py`)
- **Amaç:** Python'da karşılaşılabilen farklı hata türlerini simüle etmek ve tek bir `try...except` bloğuyla çoklu hata yakalamayı (`except (E1, E2, ...):`) göstermek.
- **Simüle Edilen Hatalar:**
  1. `ValueError`: Geçersiz dize dönüşümü (`int("abc")`)
  2. `ZeroDivisionError`: Sıfıra bölme hatası (`10 / 0`)
  3. `FileNotFoundError`: Var olmayan dosyanın açılması (`open(...)`)
  4. `TypeError`: Uyumsuz tiplerin birleştirilmesi (`"str" + 10`)
- **Çalıştırma:**
  ```bash
  python3 ex2/ft_different_errors.py
  ```
- **Örnek Çıktı:**
  ```text
  === Garden Error Types Demo ===
  Testing operation 0...
  Caught ValueError: invalid literal for int() with base 10: 'abc'
  Testing operation 1...
  Caught ZeroDivisionError: division by zero
  Testing operation 2...
  Caught FileNotFoundError: [Errno 2] No such file or directory: '/non/existent/file'
  Testing operation 3...
  Caught TypeError: can only concatenate str (not "int") to str
  Testing operation 4...
  Operation completed successfully
  All error types tested successfully!
  ```

---

### Exercise 3: Making Your Own Error Types (`ex3/ft_custom_errors.py`)
- **Amaç:** Genel Python hataları yerine projeye özgü, anlamsal açıdan zengin ve hiyerarşik özel hata sınıfları oluşturmak.
- **Hiyerarşi:**
  ```
  Exception
      └── GardenError (Varsayılan mesaj: "Unknown garden error")
              ├── PlantError (Varsayılan mesaj: "Unknown plant error")
              └── WaterError (Varsayılan mesaj: "Unknown water error")
  ```
- **Kazanım:** Polimorfizm sayesinde `except GardenError:` dendiğinde hem `PlantError` hem de `WaterError` yakalanabilir.
- **Çalıştırma:**
  ```bash
  python3 ex3/ft_custom_errors.py
  ```
- **Örnek Çıktı:**
  ```text
  === Custom Garden Errors Demo ===
  Testing PlantError...
  Caught PlantError: The tomato plant is wilting!
  Testing WaterError...
  Caught WaterError: Not enough water in the tank!
  Testing catching all garden errors...
  Caught GardenError: The tomato plant is wilting!
  Caught GardenError: Not enough water in the tank!
  All custom error types work correctly!
  ```

---

### Exercise 4: Finally Block - Always Clean Up (`ex4/ft_finally_block.py`)
- **Amaç:** Sulama sistemi veya donanım vanaları açıldığında, sulama sırasında bir hata meydana gelse (ve fonksiyon `return` ile erken sonlansa) dahi vanaların her koşulda kapatılmasını (`finally`) garanti altına almak.
- **Kural:** Bitki ismi büyük harfle başlamıyorsa (`plant_name != str.capitalize(plant_name)`), `PlantError` fırlatılır. `finally` bloğu hata çıksa da çıkmasa da çalışarak sistemi kapatır.
- **Çalıştırma:**
  ```bash
  python3 ex4/ft_finally_block.py
  ```
- **Örnek Çıktı:**
  ```text
  === Garden Watering System ===
  Testing valid plants...
  Opening watering system
  Watering Tomato: [OK]
  Watering Lettuce: [OK]
  Watering Carrots: [OK]
  Closing watering system
  Testing invalid plants...
  Opening watering system
  Watering Tomato: [OK]
  Caught PlantError: Invalid plant name to water: 'lettuce'
  .. ending tests and returning to main
  Closing watering system
  Cleanup always happens, even with errors!
  ```

---

## 🛡️ Kod Kalitesi ve Güvenilirlik Standartları

1. **Type Hints:** Tüm fonksiyon parametreleri ve dönüş tipleri açıkça belirtilmiştir (`int`, `str`, `None`, `Optional[str]`).
2. **Defensive Programming:** Beklenmeyen veri girişleri sistemi çökertmez (`graceful degradation`).
3. **Flake8 Uyumluluğu:** 79 karakter satır sınırı, PEP 8 boşluk ve girintileme kuralları tam olarak uygulanmıştır.
4. **Temiz Kaynak Yönetimi:** Donanım ve I/O kaynakları daima `finally` mekanizmalarıyla serbest bırakılır.
