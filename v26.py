from functools import reduce
baholar = [75, 88, 92, 65, 78, 95, 70, 83]
yegind = reduce(lambda a, b: a+b,baholar)
orta = yegind / len(baholar)
if orta >= 80:
    print("kuchli jamoa")
else:
    print("kuchsiz jamoa")