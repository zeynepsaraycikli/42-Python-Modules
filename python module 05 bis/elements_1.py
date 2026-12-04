"""
alchemy/elements.py - Paket içindeki element modülü
=====================================================
Bu dosya, alchemy paketinin içindeki elementleri tanımlar.

"Toprak" ve "hava" elementlerini oluşturur.
Bu fonksiyonlar paketin İÇİNDE tanımlıdır, ancak __init__.py
sadece create_air'ı dışa açar. create_earth gizli kalır.
"""


def create_earth() -> str:
    """
    Toprak elementi oluşturur.

    Bu fonksiyon __init__.py tarafından dışa AÇILMAZ.
    Doğrudan alchemy.create_earth() ile erişilemez.
    Ancak alchemy.elements.create_earth() ile erişilebilir.

    Returns:
        Toprak elementinin oluşturulduğunu belirten bir string.
    """
    return "Earth element created"


def create_air() -> str:
    """
    Hava elementi oluşturur.

    Bu fonksiyon __init__.py tarafından dışa AÇILIR.
    alchemy.create_air() ile doğrudan erişilebilir.

    Returns:
        Hava elementinin oluşturulduğunu belirten bir string.
    """
    return "Air element created"
