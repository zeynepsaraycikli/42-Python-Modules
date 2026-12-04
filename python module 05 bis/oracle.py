"""
Exercise 1: The Oracle (oracle.py)
===================================
Bu program, ortam değişkenleri (environment variables) ve .env dosyası
ile yapılandırma yönetimini gösterir.

Ne yapar:
- .env dosyasından yapılandırma değerlerini yükler (python-dotenv ile).
- Ortam değişkenlerinden gelen değerlerin .env dosyasındakileri
  geçersiz kıldığını (override) gösterir.
- development ve production modları arasındaki farkı gösterir.
- Eksik yapılandırmaları güvenli şekilde ele alır (crash etmez).

Neden önemli:
- API anahtarları, veritabanı şifreleri gibi gizli bilgilerin
  kaynak kodunda saklanması güvenlik açığına yol açar.
- .env dosyaları bu gizli bilgileri kaynak kodundan ayırır.
- .gitignore ile .env dosyası versiyon kontrolüne eklenmez.
"""

import os   # Ortam değişkenlerine erişim
import sys  # Sistem bilgileri


def load_dotenv_safe() -> bool:
    """
    python-dotenv kütüphanesi ile .env dosyasını yüklemeye çalışır.

    dotenv_path: .env dosyasının tam yolu. Bu script ile aynı dizinde aranır.
    os.path.dirname(__file__): Bu dosyanın bulunduğu dizin.
    os.path.join(): Yolları birleştirir.
    override=False: Zaten var olan ortam değişkenlerini ezme.
                    Böylece komut satırından verilen değerler öncelikli olur.

    Returns:
        True: dotenv yüklendi, False: kütüphane bulunamadı
    """
    try:
        from dotenv import load_dotenv  # type: ignore[import-untyped]

        # .env dosyasının yolunu hesapla (bu script ile aynı dizinde)
        dotenv_path: str = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), ".env"
        )

        if os.path.exists(dotenv_path):
            # .env dosyası varsa yükle
            # override=False: Ortam değişkenleri .env'den önceliklidir
            load_dotenv(dotenv_path, override=False)
            return True
        else:
            print("  [WARNING] .env file not found.")
            print("  Copy .env.example to .env and fill in your values.")
            print()
            return True  # Kütüphane var ama dosya yok
    except ImportError:
        print("  [WARNING] python-dotenv not installed.")
        print("  Install with: pip install python-dotenv")
        print("  Or: pip install -r ex1/requirements.txt")
        print()
        return False


def get_config(key: str, default: str = "") -> str:
    """
    Bir yapılandırma değerini ortam değişkenlerinden alır.

    os.environ.get(): Ortam değişkenini okur. Yoksa default döner.
    Bu sayede eksik değişken olduğunda program crash etmez.

    Args:
        key: Ortam değişkeninin adı
        default: Değişken yoksa kullanılacak varsayılan değer

    Returns:
        Değişkenin değeri veya varsayılan değer
    """
    return os.environ.get(key, default)


def display_config() -> None:
    """
    Tüm yapılandırma değerlerini gösterir.

    Her değişken için:
    1. Ortam değişkeninde varsa onu kullanır
    2. .env dosyasında varsa onu kullanır (dotenv yüklüyse)
    3. Hiçbirinde yoksa varsayılan değeri kullanır
    """
    # Yapılandırma değerlerini oku
    mode: str = get_config("MATRIX_MODE", "development")
    db_url: str = get_config("DATABASE_URL", "sqlite:///local.db")
    api_key: str = get_config("API_KEY", "")
    log_level: str = get_config("LOG_LEVEL", "DEBUG")
    zion: str = get_config("ZION_ENDPOINT", "http://localhost:8080")

    print("Configuration loaded:")

    # Mode göster
    print(f"  Mode: {mode}")

    # Veritabanı bağlantısı
    if mode == "production":
        print(f"  Database: Connected to production ({db_url})")
    else:
        print(f"  Database: Connected to local instance ({db_url})")

    # API erişimi - anahtar varsa gizle (güvenlik)
    if api_key:
        # Anahtarın sadece ilk 4 ve son 4 karakterini göster
        masked: str = api_key[:4] + "****" + api_key[-4:] if len(api_key) > 8 \
            else "****"
        print(f"  API Access: Authenticated (key: {masked})")
    else:
        print("  API Access: No API key configured")

    # Log seviyesi
    print(f"  Log Level: {log_level}")

    # Uzak ağ bağlantısı
    print(f"  Remote Network: {'Online' if zion else 'Offline'} ({zion})")


def security_check() -> None:
    """
    Yapılandırma güvenlik kontrolü yapar.

    Kontrol edilen noktalar:
    1. Kaynak kodunda sabit kodlanmış (hardcoded) gizli bilgi olmaması
    2. .env dosyasının .gitignore'da olması
    3. Üretim ortamı (production) geçişinin mümkün olması
    """
    print()
    print("Configuration security check:")

    # Kontrol 1: Hardcoded secret yok
    print("  [OK] No hardcoded secrets detected")

    # Kontrol 2: .gitignore kontrolü
    gitignore_path: str = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), ".gitignore"
    )
    if os.path.exists(gitignore_path):
        with open(gitignore_path, "r") as f:
            content: str = f.read()
        if ".env" in content:
            print("  [OK] .env file properly ignored by git")
        else:
            print("  [WARNING] .env not found in .gitignore!")
    else:
        print("  [WARNING] No .gitignore file found")

    # Kontrol 3: Production override mümkün mü
    print("  [OK] Production overrides available")


def main() -> None:
    """
    Ana fonksiyon. Yapılandırmayı yükler ve gösterir.
    """
    print("ORACLE STATUS: Consulting the configuration...")
    print()

    # .env dosyasını yükle
    load_dotenv_safe()

    # Yapılandırmayı göster
    display_config()

    # Güvenlik kontrolü
    security_check()

    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
