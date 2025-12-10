"""
1. Feladat
Írj egy programot, amely a felhasználótól bekéri egy kutya nevét, életkorát, fajtáját, és azt hogy rendelkezik-e érvényes oltással veszettség ellen! Az adatokat tárolja a program szótárban, és írja ki a képernyőre az adatszerkezetet!
"""
kutya = {}
kutya["Név:"] = input("Add meg a kutyád nevét: ")
kutya["Kor:"] = input("Add meg a kutyád életkorát: ")
kutya["Fajta:"] = input("Add meg a kutyád fajtáját: ")
kutya["Oltás:"] = input("Rendelkezik érvényes oltással veszettség ellen: ")

for kulcs, ertek in kutya.items():
    print(f"{kulcs} {ertek}")