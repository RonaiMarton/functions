"""
Írj egy programot, amely tartalmaz egy 'paros_e' nevű függvényt,
amely True értékkel tér vissza, ha a paraméterként átvett listaelemek (egész számok) között van páros, ellenkező esetben a visszatérési érték False! 
A program tartalmazza a függvény hívását is!
"""
num = [-1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 1]

def paros_e(num):
    for i in num:
        if i % 2 == 0:
            x = True
            break
        else:
            x = False
    return x
    
print(paros_e(num))