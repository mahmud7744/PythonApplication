import random
    
while True:
    print("Vali :")
    valik=input("Ülesanded 1-31, 0 - väljumiseks")
    if valik == "1":
        print("Valisid 1. Sisestatakse 15 arvu. Määrata, mitu neist on täisarvud.")
        for i in range(15):
            try:
                arv = float(input(f"Sisesta {i+1}. arv: "))
                if arv.isinteger():
                    print(f"{arv} on täisarv")
                else:
                    print(f"{arv} ei ole täisarv.")
            except ValueError:
                print("Vale sisend! Palun sisesta arv.")
    elif valik=="2":
        print("Valisid 2 Valisisd 2. Küsi kasutajalt arv A ja leia kõigi naturaalarvude summa vahemikus 1 kuni  A.")
        summa=0
        while True:
            try:
                A=int(input("Sisesta naturaalarv"))
                if A < 1:
                    print("Vale sisend! Palun sisesta naturaalarv (A >= 1).")
                    continue
                else:
                    break
            except ValueError:
                print("Vale sisend! Palun sisestage täisarv.")
        for i in range(1, A +1):
            summa += i
        print(f"Kõigi naturaalarvude summa vahemikus 1 kuni {A} on: {summa}")
    elif valik =="3":
        print("Valisid 3. Sisestatakse 8 arvu. Leida nende korrutis (ainult positiivsete arvude puhul)")
        korrutis= 1
        for i in range(8):
            try:
                arv=float(input(f"Sisesta {i+1}. arv: "))
                if arv > 0:
                    korrutis *= arv
                else:
                    print(f"{arv} ei ole positiivne arv")
            except ValueError:
                print("Vale sisend! Palun sisesta arv.")
        print(f"Positiivsete arvude korrutis on: {korrutis}")
    elif valik =="4":
        print("Valisid 4. Koosta programm, mis väljastab ekraanile arvude ruudu vahemikus 10 kuni 20")
        for i in range(10, 21):
            print(f"{i} ruut on : {i**2}")
    elif valik =="5":
        print("Valisid 5. Koosta programm, mis arvutab ainult negatiivsete  arvude summa N sisestatud arvu seast. N väärtus sisestatakse klaviatuurilt.")
        while True:
            try:
                N=int(input("Sisesta täisarv N: "))
                break
            except ValueError:
                print("Vale sisend! Palun sisestage täisarv.")
        summa += 0
        for i in range(N):
            try:
                arv = float (input(f"Susesta {i+1}. arv: "))
                if arv < 0:
                    summa+= arv
            except ValueError:
                print("Vale sisend! Palun sisesta arv.")
        print(f"Negatiivsete arvude summa on : {summa}")
    elif valik =="6":
        print("""Valisid 6. Klaviatuurilt sisestatakse N arvu.
        Koosta programm, mis määrab sisestatud arvude seast:
        negatiivsete arvude arvu,
        positiivsete arvude arvu,
        nullide arvu.
        (N väärtus sisestatakse klaviatuurilt.)""")
        N = int(input("Sisesta arvu N: "))
        positiivsed = 0
        negatiivsed = 0
        nullid = 0
        for i in range(N):
            try:
                arv = float(input(f"Sisesta {i + 1}. arv: "))
                if arv > 0:
                   positiivsed += 1
                elif arv < 0:
                   negatiivsed += 1
                else:
                    nullid += 1
            except ValueError:
                print("Vale sisend! Palun sisesta arv.")
        print("Positiivseid:", positiivsed)
        print("Negatiivseid:", negatiivsed)
        print("Nulle:", nullid)
    elif valik =="7":
        print("Valisid 7. Väljasta ekraanile arvud, mis on K-ga jaguvad vahemikust [A, B].")
        while True:
            try:
                A = int(input("Sisesta arv A: "))
                B = int(input("Sisesta arv B: "))
                K = int(input("Sisesta arv K: "))
                if A > B:
                    print("Vale sisend! A peab olema väiksem või võrdne B-ga")
                    continue
                if K ==0:
                    print("Vale sisend! K ei tohi olla 0")
                    continue
                break
            except ValueError:
                print("Vale sisend! Palun sisesta täisarvud.")
        for i in range(A, B +1):
            if i % K == 0: 
                print(f"{i} on {K}-ga jaguv")
    elif valik == "10":
        print("Valisid 10. Sisestatakse 10 arvu paari. Väljasta igast paarist suurem arv.")
        for i in range(10):
            try:
              arv1 = float(input(f"Sisesta {i+1}. paari esimene arv: "))
              arv2 = float(input(f"Sisesta {i+1}. paari teine arv: "))
              if arv1 > arv2:
                print(f"Suurem on {arv1}")
              elif arv2 > arv1:
                print(f"Suurem on {arv2}")
              else:
                print("Arvud on võrdsed")
            except ValueError:
              print("Vale sisend! Palun sisesta arv.")
    elif valik == "15":
        print("Valisid 15. Väljasta 10 rida, igal real arvud 0-st kuni 9-ni.")
        for i in range(10):
            print("0 1 2 3 4 5 6 7 8 9")
    elif valik == "17":
        print("Valisid 17. Väljasta veeruna kasutaja määratud arvu korrutustabel.")
        try:
            arv = int(input("Sisesta arv: "))
            for i in range(1, 10):
              print(f"{arv}*{i}={arv * i}")
        except ValueError:
            print("Vale sisend! Palun sisesta täisarv.")
    elif valik == "28":
        print("Valisid 28. Mini-loterii. Arva ära arvuti mõeldud arv (1 kuni 10).")
        salajane_arv = random.randint(1, 10)
        katsed = 0
        while True:
            try:
              pakkumine = int(input("Paku arv (1-10): "))
              katsed += 1
              if pakkumine == salajane_arv:
                print(f"Õige! Arvasid ära {katsed} katsega.")
                break
              elif pakkumine < salajane_arv:
                print("Liiga väike! Proovi uuesti.")
              else:
                print("Liiga suur! Proovi uuesti.")
            except ValueError:
              print("Vale sisend! Palun sisesta täisarv.")
    elif valik == "29":
        print("Valisid 29. Väljasta veeruna read etteantud kujul.")
        for i in range(9):
            if i == 0:
              print("x 0 0 0 0 0 0 0 0")
            elif i == 1:
              print("x x 0 0 0 0 0 0 0")
            elif i == 2:
              print("x 0 x 0 0 0 0 0 0")
            elif i == 3:
              print("x 0 0 x 0 0 0 0 0")
            elif i == 4:
              print("x 0 0 0 x 0 0 0 0")
            elif i == 5:
              print("x 0 0 0 0 x 0 0 0")
            elif i == 6:
              print("x 0 0 0 0 0 x 0 0")
            elif i == 7:
              print("x 0 0 0 0 0 0 x 0")
            elif i == 8:
              print("x 0 0 0 0 0 0 0 x")

    elif valik =="0":
        print("Väljumine....")
        break
    else:
        print("Vale valik:")