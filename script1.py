import random

secenekler = ["taş", "kağıt", "makas"]

print("Taş-Kağıt-Makas oyununa hoş geldin!")
print("Çıkmak için 'q' yaz.")

while True:
    kullanici = input("Seçimini yap (taş, kağıt, makas): ").lower()

    if kullanici == "q":
        print("Oyun bitti!")
        break


    if kullanici not in secenekler:
        print("Geçersiz seçim, tekrar dene.")
        continue

    bilgisayar = random.choice(secenekler)
    print(f"Bilgisayarın seçimi: {bilgisayar}")

    if kullanici == bilgisayar:
        print("Berabere!")
    elif (
        (kullanici == "taş" and bilgisayar == "makas") or
        (kullanici == "kağıt" and bilgisayar == "taş") or
        (kullanici == "makas" and bilgisayar == "kağıt")
    ):
        print("Kazandın! ")
    else:
        print("Kaybettin! ")

    print("-" * 30)