import math

son = float(input("Son kiriting: "))

if son < 0:
    print("Xato! Manfiy sonning kvadrat ildizi mavjud emas.")
else:
    print("Kvadrat ildizi:", math.sqrt(son))