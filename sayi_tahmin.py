import random


def sayi_al():
    """Kullanıcıdan 1-100 arasında geçerli bir sayı alır."""
    while True:
        girdi = input("Tahminin (1-100): ")
        try:
            sayi = int(girdi)
        except ValueError:
            print("Lütfen bir sayı yaz.")
            continue
        if 1 <= sayi <= 100:
            return sayi
        print("Sayı 1 ile 100 arasında olmalı.")


def oyna():
    """Tek bir tur oynatır."""
    gizli_sayi = random.randint(1, 100)
    hak = 7

    print("\nAklımdan 1-100 arasında bir sayı tuttum.")

    for deneme in range(1, hak + 1):
        print(f"\n{deneme}. deneme (toplam {hak} hakkın var)")
        tahmin = sayi_al()

        if tahmin == gizli_sayi:
            print(f"Tebrikler! {deneme}. denemede bildin.")
            return
        elif tahmin < gizli_sayi:
            print("Daha büyük bir sayı söyle.")
        else:
            print("Daha küçük bir sayı söyle.")

    print(f"\nHakkın bitti. Tuttuğum sayı {gizli_sayi} idi.")


def main():
    print("=== SAYI TAHMİN OYUNU ===")
    while True:
        oyna()
        cevap = input("\nTekrar oynamak ister misin? (e/h): ")
        if cevap.strip().lower() != "e":
            print("Görüşürüz!")
            break


if __name__ == "__main__":
    main()
