"""
alchemy/__init__.py - Paketin giriş kapısı (gateway)
======================================================
Bu dosya, "alchemy" klasörünü bir Python PAKET'e dönüştürür.

__init__.py dosyasının iki görevi vardır:
1. Klasörü bir Python paketi olarak tanımlamak
2. Paketin dış dünyaya neyi gösterip neyi gizleyeceğini belirlemek

Burada sadece create_air fonksiyonunu dışa açıyoruz (import ediyoruz).
create_earth fonksiyonu alchemy/elements.py içinde tanımlı olmasına rağmen
buradan import edilmediği için alchemy.create_earth() ile ERİŞİLEMEZ.

Bu, "encapsulation" (kapsülleme) kavramının uygulamasıdır:
- Paketin iç yapısı gizlenir
- Sadece istenen arayüz dışa açılır
"""

# Sadece create_air'ı dışa aç
# Bu satır sayesinde: import alchemy; alchemy.create_air() çalışır
# Ama: alchemy.create_earth() ÇALIŞMAZ (AttributeError verir)
from alchemy.elements import create_air  # noqa: F401

# Not: create_earth burada import EDİLMEDİ
# Bu yüzden dışarıdan erişilemez
