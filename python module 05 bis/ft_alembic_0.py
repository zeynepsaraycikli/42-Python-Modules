"""
Exercise 2 - Test Script 0: ft_alembic_0.py
=============================================
Bu test script'i, kök dizindeki elements.py modülünü test eder.

"import ..." yapısını kullanarak elements modülüne erişir
ve create_fire fonksiyonunu çağırır.

import elements:
  -> Kök dizindeki elements.py dosyasını import eder
  -> elements.create_fire() ile fonksiyona erişiriz
"""

# Kök dizindeki elements.py'yi import et
# Bu "import ..." yapısıdır (modül doğrudan import edilir)
import elements

if __name__ == "__main__":
    print("=== Alembic 0 ===")
    print("Using: 'import ...' structure to access elements.py")
    print(f"Testing create_fire: {elements.create_fire()}")
