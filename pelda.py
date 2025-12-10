ures_szotar = {}

szemely = {
    "nev": "Kis Ferenc",
    "kor": "25",
    "varos": "Budapest"
}

#kiíratás kulcsok alapján
print(szemely["nev"])
print(szemely["kor"])
print(szemely.get("kor"))
# print(szemely["telefon"])
print(szemely.get("telefon", "Nincs a szótárban ez a kulcs"))
print(szemely["varos"])

#érték módosítás
szemely["kor"] = 26
print(szemely["kor"])

#érték hozzáadása
szemely["neme"] = "Férfi"
print(szemely["neme"])

#érték törlés
del szemely["varos"]
print(szemely.get("varos", "Nincs a szótárban ez a kulcs"))

#in operator
if "nev" in szemely:
    print("A keresett kulcs megtalálható")

if "bankszamla" not in szemely:
    print("A kulcs nem található")

#kulcs érték párok elérése
for kulcs, ertek in szemely.items():
    print(f"{kulcs} {ertek}")