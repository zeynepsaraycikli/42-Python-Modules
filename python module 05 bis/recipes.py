"""
Exercise 3: alchemy/transmutation/recipes.py - Dönüşüm tarifleri
===================================================================
Bu dosya, alt paket (subpackage) içindeki bir modüldür.

İçinde absolute ve relative import'ların birlikte kullanımı gösterilir.

lead_to_gold fonksiyonu:
- Hava elementi (relative import ile)
- Güç iksiri (relative import ile)
- Ateş elementi (absolute import ile)
bunları birleştirerek kurşunu altına dönüştüren bir tarif oluşturur.

Import türleri:
1. Absolute import: from elements import create_fire
   -> Kök dizindeki modüle tam yol ile erişir
   -> Her yerden aynı şekilde çalışır
   -> Daha okunabilir, hangi modülden geldiği açık

2. Relative import: from ..elements import create_air
   -> ".." iki üst dizine çıkar (transmutation -> alchemy)
   -> Paket içindeki modüllere kısa yoldan erişir
   -> Paket yeniden adlandırılsa bile çalışmaya devam eder
"""

# ABSOLUTE import: Kök dizindeki elements.py'den
# Tam modül yolu kullanılır
from elements import create_fire  # type: ignore[import-untyped]

# RELATIVE import: İki üst dizindeki (alchemy/) elements.py'den
# ".." -> alchemy/transmutation'dan alchemy/'ya çıkar
from ..elements import create_air

# RELATIVE import: Bir üst dizindeki (alchemy/) potions.py'den
# "." -> mevcut paketin üstü (alchemy/)
from ..potions import strength_potion


def lead_to_gold() -> str:
    """
    Kurşunu altına dönüştüren tarif.

    Üç farklı kaynaktan malzeme toplar:
    1. create_air -> relative import (..elements)
    2. strength_potion -> relative import (..potions)
    3. create_fire -> absolute import (elements)

    Returns:
        Dönüşüm tarifini içeren bir string.
    """
    air: str = create_air()
    potion: str = strength_potion()
    fire: str = create_fire()
    return (
        f"Recipe transmuting Lead to Gold: brew '{air}' "
        f"and '{potion}' mixed with '{fire}'"
    )
