import random

secenekler = ["tas", "kagit", "makas"]

while True:
    kullanici = input("Tas, kagit ya da makas seç (çıkmak için 'q'): ").lower()

    if kullanici == "q":
        print("Oyun bitti.")
        break

    if kullanici not in secenekler:
        print("Gecersiz secim!")
        continue

    bilgisayar = random.choice(secenekler)
    print("Bilgisayar:", bilgisayar)

    if kullanici == bilgisayar:
        print("Berabere!")
    elif (kullanici == "tas" and bilgisayar == "makas") or \
         (kullanici == "kagit" and bilgisayar == "tas") or \
         (kullanici == "makas" and bilgisayar == "kagit"):
        print("Kazandin!")
    else:
        print("Kaybettin!")