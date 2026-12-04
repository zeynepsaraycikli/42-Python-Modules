"""
Exercise 3: alchemy/potions.py - İksir modülü
================================================
Bu dosya, dört temel elementi birleştirerek iksirler üretir.

İki iksir tanımlanır:
- healing_potion: Toprak + Hava elementlerinden şifa iksiri
- strength_potion: Ateş + Su elementlerinden güç iksiri

Import mekanizmaları:
- Relative import (..): Aynı paket içindeki modüllere erişim
  -> from .elements import create_earth, create_air
- Absolute import: Paket dışındaki modüllere erişim
  -> from elements import create_fire, create_water
  (Kök dizindeki elements.py)
"""

# Relative import: Aynı paketin (alchemy) içindeki elements modülünden
# "." (nokta) mevcut paketin kendi dizinini temsil eder
# Bu, alchemy/elements.py dosyasından import eder
from .elements import create_earth, create_air

# Absolute import: Kök dizindeki elements.py modülünden
# Bu, paketin DIŞINDA bir modüle erişir
from elements import create_fire, create_water  # type: ignore[import-untyped]


def healing_potion() -> str:
    """
    Şifa iksiri üretir.

    Toprak ve Hava elementlerini birleştirir.
    Relative import ile alchemy/elements.py'den gelen fonksiyonları kullanır.

    Returns:
        İksir tarifini içeren bir string.
    """
    earth: str = create_earth()
    air: str = create_air()
    return f"Healing potion brewed with '{earth}' and '{air}'"


def strength_potion() -> str:
    """
    Güç iksiri üretir.

    Ateş ve Su elementlerini birleştirir.
    Absolute import ile kök dizindeki elements.py'den gelen fonksiyonları kullanır.

    Returns:
        İksir tarifini içeren bir string.
    """
    fire: str = create_fire()
    water: str = create_water()
    return f"Strength potion brewed with '{fire}' and '{water}'"
