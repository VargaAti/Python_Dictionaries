"""
2. Feladat
Írj egy programot, amely szótárban tárolja egy macska nevét, korát. A felhasználónak legyen lehetősége megváltoztatni az egyik tárolt adatot. A program írja ki a felhasználó választása alapján az egyik adatot, kérdezze meg, mire módosítsa, végül írja ki a képernyőre a frissített adatszerkezetet!
"""
macska = {}
macska["Név:"] = input("Add meg a cicád nevét! ")
macska["Kor:"] = input("Add meg a cicád életkorát! ")
if input("Melyik adatot szeretnéd megváltoztatni? (Név/Kor) ") == "Név":
    macska["Név:"] = input("Add meg a cicád nevét! ")
else:
    macska["Kor:"] = input("Add meg a cicád életkorát! ")

for kulcs, ertek in macska.items():
    print(f"{kulcs} {ertek}")