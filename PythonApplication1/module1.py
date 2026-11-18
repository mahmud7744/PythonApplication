# Nimi



nimi = input("Sisesta oma nimi: ")
if nimi.lower () == "juku":
    print("Lähme Jukugua kinno!")
    if nimi.isupper(): print("Ära karju, Juku!")
else:
    print("Täna kinno ei minda")


# Vanus

vanus = input("Sisesta oma vanus: ")
if vanus.isdigit():
    vanus = int(vanus)
    if vanus < 6:
        pilet ="tasutapilet"
    elif 15 < vanus < 65:
        pilet="täispilet"
    elif vanus >= 65:
        pilet="sooduspilet"     
    else:
        print("viga andmetes")
    print(f"Juku vanus on {vanus} aastat, seega on vaja osta {pilet}.")
else:
    print("Täna kinno ei minda.")


 # 2. Pinginaabrid

nimi1 = input("Sisesta oma nimi")
nimi2 = input ("Sisesta oma nimi")
if nimi1.isalpha() and nimi2.isalpha :
    print(f"Tere {nimi1.capitalize()} ja {nimi1.capitalize()}")
    if nimi1 in ["Joonas, Kenneth"] and nimi2 in ["Joonas, Kenneth"]:
        print(f"Inimesed {nimi1} ja {nimi2} on täna pinginaabrid")
    else:
        print("Inimesed ei ole täna pinginaabrid")
else:
    print("Palun sisesta nimed õigesti")



ristkyliku_pikkus = float(input("Sisesta pikkus"))
ristkyliku_laius = float(input("Sisesta laius"))
pindala = {ristkyliku_pikkus} * {ristkyliku_laius}
print(f"Toan pindala on {pindala}")
remont =input(f"Kas sa soovid remonti teha? (Jah/ei) ")
if remont.lower() == "Jah":
    rm_hind=float(input("Sisesta ruutmeetri hind: "))
    remont_hind = pindala *rm_hind
    print(f"Põranda vahetamise hind on {remont_hind} eurot")
    prof=input("Kas kasutad professionaali abi? (Jah/Ei)")
    if prof.lower() == "jah":
        too_hind = float(input("Sisesta töö hind ruutmeetri kohta: "))
        koguhind=remont_hind + (pindala*too_hind)
        print(f"Remondi kogu hind koos tööga on {round(koguhind,2)} eurot.")
else:
    print("Remonti ei tehta.")


try:
    toote_alghind = float(input("Sisesta toote alghind"))
    if toote_alghind > 700:
        hind = toote_alghind*0.7
    else:
        hind=toote_alghind
    print(f"Lõplik hind on {round(hind,2)} eurot")
except ValueError:
    print("Palun sisesta hind numbrina")

try:
    temperatuur = float(input("Sisesta toatemperatuur"))
    if temperatuur > 18:
        print("Toatemperatuur on üle 18 kraadi")
    else:
        print("Toatemperatuur on 18 kraadi või madalam")
except ValueError:
    print("Palun sisesta temperatuur numbrina") 


try:
    esimene_külg = float(input("Sisesta esimene külg: "))
    teine_külg = float(input("Sisesta teine külg: "))
    kolmas_külg = float(input("Sisesta kolmas külg: "))
    neljas_külg = float(input("Sisesta neljas külg: "))
    if esimene_külg>0 and teine_külg>0 and kolmas_külg>0 and neljas_külg>0:
        if esimene_külg == teine_külg == kolmas_külg == neljas_külg:
            print("Tegemist on ruuduga")
        else:
            print("Nelinurga küljed")
    else:
        print("Viga: küljed peavad olema positiivsed")
except ValueError:
    print("Viga: on vaja ujukomaarv")


try:
    arv1= float(input("Sisesta esimene arv: "))
    arv2 = float(input("Sisesta teine arv: "))
    tehe = input("Vali tehe (+, -, *, /): ")
    if tehe == "+":
        print("tulemus", arv1+arv2)
    elif tehe == "-":
        print("tulemus", arv1-arv2)
    elif tehe == "*":
        print("tulemus", arv1*arv2)
    elif tehe == "/":
        if arv2 == 0:
            print("Nulliga ei saa jagada")
        else:
             print("tulemus", arv1/arv2)
    else:
        print("Palun sisetsa õige tehtemärk")

except ValueError:
    print("Viga: oli vaja sisestada arvud")


