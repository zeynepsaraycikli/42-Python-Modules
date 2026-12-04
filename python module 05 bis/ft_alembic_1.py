"""
Exercise 2 - Test Script 1: ft_alembic_1.py
=============================================
Bu test script'i, alchemy paketinin arayüzünü test eder.

Gösterir:
1. __init__.py'nin dışa açtığı create_air fonksiyonuna erişim (ÇALIŞIR)
2. __init__.py'nin dışa AÇMADIĞI create_earth fonksiyonuna erişim (HATA VERİR)

Bu, __init__.py'nin nasıl "kapı bekçisi" rolü üstlendiğini gösterir.
"""

# alchemy paketini import et
# Bu, alchemy/__init__.py dosyasını çalıştırır
import alchemy

if __name__ == "__main__":
    print("=== Alembic 1 ===")
    print("Accessing the alchemy module using 'import alchemy'")

    # create_air __init__.py'de import edildi, bu yüzden erişilebilir
    print(f"Testing create_air: {alchemy.create_air()}")

    print("Now show that not all functions can be reached")
    print("This will raise an exception!")

    # create_earth __init__.py'de import EDİLMEDİ
    # Bu yüzden AttributeError hatası verecek
    # mypy uyarısı bekleniyor - bu bilerek yapılmıştır
    print(f"Testing the hidden create_earth: {alchemy.create_earth()}")  # type: ignore[attr-defined]
