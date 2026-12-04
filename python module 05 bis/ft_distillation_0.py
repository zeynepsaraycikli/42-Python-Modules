"""
Exercise 3 - Test Script: ft_distillation_0.py
================================================
Bu test script'i, alchemy/potions.py modülünü test eder.

"from ... import ..." yapısını kullanarak potions modülüne
doğrudan erişir ve her iki iksiri de test eder.

from alchemy.potions import healing_potion, strength_potion:
  -> alchemy paketinin potions alt modülünden
  -> healing_potion ve strength_potion fonksiyonlarını import eder
"""

# from ... import ... yapısı:
# Spesifik fonksiyonları doğrudan import eder
# Böylece alchemy.potions.healing_potion() yerine healing_potion() yazabiliriz
from alchemy.potions import healing_potion, strength_potion

if __name__ == "__main__":
    print("=== Distillation 0 ===")
    print("Direct access to alchemy/potions.py")
    print(f"Testing strength_potion: {strength_potion()}")
    print(f"Testing healing_potion: {healing_potion()}")
