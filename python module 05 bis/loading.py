"""
Exercise 0 - Part 2: Stocking the Reagents (loading.py)
========================================================
Bu program, dış kütüphanelerin (pandas, numpy) kurulup kurulmadığını kontrol eder.

Ne yapar:
- pandas ve numpy kütüphanelerinin kurulu olup olmadığını tespit eder.
- Kuruluysa versiyonlarını gösterir.
- Kurulu değilse pip ve Poetry ile nasıl kurulacağını anlatır.
- pip ve Poetry arasındaki farkı açıklar.

Neden önemli:
- Bağımlılık yönetimi, projelerinizin tekrarlanabilir olmasını sağlar.
- requirements.txt ve pyproject.toml dosyaları bu amaca hizmet eder.
"""

import importlib  # Modülleri dinamik olarak import etmek için
import sys        # Python versiyonu bilgisi için


def check_reagent(name: str) -> tuple[bool, str]:
    """
    Bir kütüphanenin (reagent) kurulu olup olmadığını kontrol eder.

    importlib.import_module(): Bir modülü ismine göre dinamik olarak yükler.
    Bu sayede try/except ile kontrol yapabiliriz.

    Args:
        name: Kontrol edilecek kütüphanenin adı (örn: "pandas")

    Returns:
        (kurulu_mu, versiyon_veya_hata_mesaji) şeklinde bir tuple
    """
    try:
        # Modülü dinamik olarak import et
        module = importlib.import_module(name)
        # __version__ özelliğinden versiyonu al
        version: str = getattr(module, "__version__", "unknown")
        return (True, version)
    except ImportError:
        # Modül bulunamadıysa
        return (False, "Not installed")


def display_reagent_status(name: str, description: str) -> None:
    """
    Bir kütüphanenin durumunu ekrana yazdırır.

    Args:
        name: Kütüphane adı
        description: Kütüphanenin ne işe yaradığı
    """
    installed, version = check_reagent(name)

    if installed:
        # Kütüphane kurulu: yeşil onay
        print(f"  [OK] {name} ({version}) - {description}")
    else:
        # Kütüphane kurulu değil: kırmızı uyarı
        print(f"  [MISSING] {name} - {description}")
        print(f"           Install with: pip install {name}")
        print(f"           Or with Poetry: poetry add {name}")


def display_pip_vs_poetry() -> None:
    """
    pip ve Poetry arasındaki farkı açıklar.

    pip: Python'un varsayılan paket yöneticisi.
         requirements.txt dosyasını kullanır.
    Poetry: Daha gelişmiş bir paket yöneticisi.
            pyproject.toml ve poetry.lock dosyalarını kullanır.
    """
    print("pip vs Poetry:")
    print("  requirements.txt declares what to install;")
    print("  pip resolves it at install time.")
    print("  pyproject.toml declares the same constraints,")
    print("  and Poetry pins the resolved versions in poetry.lock")
    print("  so every install is identical.")


def main() -> None:
    """
    Ana fonksiyon. Tüm kütüphaneleri kontrol eder ve sonuçları gösterir.
    """
    print("REAGENT STATUS: Loading reagents...")
    print()
    print(f"Python version: {sys.version}")
    print()
    print("Checking dependencies:")
    print()

    # Her bir kütüphaneyi kontrol et
    # (kütüphane adı, açıklama) çiftleri
    reagents: list[tuple[str, str]] = [
        ("pandas", "Data manipulation ready"),
        ("numpy", "Numerical computation ready"),
    ]

    all_installed: bool = True
    for name, description in reagents:
        installed, _ = check_reagent(name)
        if not installed:
            all_installed = False
        display_reagent_status(name, description)

    print()
    display_pip_vs_poetry()
    print()

    if all_installed:
        print("All reagents present and accounted for.")
    else:
        print("Some reagents are missing!")
        print("Install them with:")
        print("  pip install -r ex0/requirements.txt")
        print("  Or: poetry install")


if __name__ == "__main__":
    main()
