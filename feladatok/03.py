"""
Írj egy programot, amely tartalmaz egy 'harommal_oszthatok' nevű függvényt, 
amely a paraméterként átvett listában megvizsgálja, hogy hány darab hárommal osztható szám van, 
és ezzel az értékkel tér vissza! A program tartalmazza a függvény hívását is!
"""
num = [-1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
harom_l = []

def harommal_oszthatok(num):
    for i in num:
        if i % 3 == 0:
            harom_l.append(i)
    return len(harom_l)
    
print(harommal_oszthatok(num))