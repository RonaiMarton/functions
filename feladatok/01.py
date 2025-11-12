"""
Írj egy programot, amely tartalmaz egy 'osszegzo' nevű függvényt, 
ami a paraméterként átvett listaelemeket (egész számokat) összeadja és az összegükkel tér vissza!
A program tartalmazza a függvény hívását is!
"""
num = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
def osszegzo(num):
    sum = 0
    for i in num:
        sum = sum + i
    return sum

print(osszegzo(num))