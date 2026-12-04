"""
Exercise 0 - Part 1: The Sealed Laboratory (construct.py)
=========================================================
Bu program, Python sanal ortamı (virtual environment) hakkında bilgi verir.

Ne yapar:
- Programın bir sanal ortam (venv) içinde çalışıp çalışmadığını tespit eder.
- Çalışıyorsa ortam bilgilerini gösterir (Python yolu, ortam adı, paket yolu).
- Çalışmıyorsa kullanıcıya nasıl sanal ortam oluşturacağını anlatır.

Neden önemli:
- Sanal ortam, projeye özel bağımlılıkları izole eder.
- Global Python kurulumunu kirletmeden paket yükleyebilirsiniz.
"""

import os    # İşletim sistemi ile etkileşim (ortam değişkenleri, yollar)
import sys   # Python yorumlayıcısı hakkında bilgi (yol, prefix)
import site  # Site-packages dizini bilgisi


def is_virtual_env() -> bool:
    """
    Sanal ortam içinde olup olmadığımızı kontrol eder.

    sys.prefix: Mevcut Python yorumlayıcısının kurulum yolu.
    sys.base_prefix: Orijinal (global) Python'un kurulum yolu.

    Eğer bu ikisi farklıysa, bir sanal ortam içindeyiz demektir.
    Çünkü sanal ortam kendi prefix'ini oluşturur.
    """
    return sys.prefix != sys.base_prefix


def get_venv_name() -> str:
    """
    Sanal ortamın adını döndürür.

    os.path.basename: Bir yolun en son parçasını alır.
    Örnek: "/home/user/lab_env" -> "lab_env"
    """
    return os.path.basename(sys.prefix)


def display_venv_info() -> None:
    """
    Sanal ortam bilgilerini ekrana yazdırır.

    site.getsitepackages(): Paketlerin yüklendiği dizinleri listeler.
    Bu, pip install ile yüklenen paketlerin nereye gittiğini gösterir.
    """
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {get_venv_name()}")
    print(f"Environment Path: {sys.prefix}")
    print()
    print("SUCCESS: You are working in an isolated environment!")
    print("Safe to install reagents without affecting")
    print("the global system.")
    print()

    # Paket kurulum yollarını göster
    packages: list[str] = site.getsitepackages()
    print("Reagent installation path:")
    for path in packages:
        print(f"  {path}")


def display_no_venv_info() -> None:
    """
    Sanal ortam yoksa uyarı ve talimatları ekrana yazdırır.

    Kullanıcıya hem Unix hem de Windows için komutları gösterir.
    """
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected")
    print()
    print("WARNING: You are in the global environment!")
    print("Every reagent you install here leaks into the whole system.")
    print()
    print("To seal the laboratory, run:")
    print("  python3 -m venv lab_env")
    print("  source lab_env/bin/activate   # On Unix")
    print("  lab_env\\Scripts\\activate       # On Windows")
    print()
    print("Then run this program again.")


def main() -> None:
    """
    Ana fonksiyon. Sanal ortam kontrolü yapıp uygun çıktıyı verir.
    """
    if is_virtual_env():
        # Sanal ortam içindeyiz
        print("LABORATORY STATUS: The laboratory is sealed")
        print()
        display_venv_info()
    else:
        # Sanal ortam dışındayız
        print("LABORATORY STATUS: You are working in the open")
        print()
        display_no_venv_info()


# Bu dosya doğrudan çalıştırıldığında main() fonksiyonunu çağır
# import edildiğinde ise çalıştırma
if __name__ == "__main__":
    main()
