"""
Exercise 2: Root-level elements.py
====================================
Bu dosya, projenin kök dizininde bulunan temel elementleri tanımlar.

Buradaki fonksiyonlar "ateş" ve "su" elementlerini oluşturur.
Bu modül, paket (package) dışındadır - doğrudan import edilebilir.

Not: alchemy/elements.py ile karıştırmayın!
     Bu dosya kök dizindedir, alchemy/elements.py ise paketin içindedir.
"""


def create_fire() -> str:
    """
    Ateş elementi oluşturur.

    Returns:
        Ateş elementinin oluşturulduğunu belirten bir string.
    """
    return "Fire element created"


def create_water() -> str:
    """
    Su elementi oluşturur.

    Returns:
        Su elementinin oluşturulduğunu belirten bir string.
    """
    return "Water element created"
