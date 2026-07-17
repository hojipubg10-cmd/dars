shaharlar = {
    "TOS": "Toshkent",
    "SAM": "Samarqand",
    "BUX": "Buxoro"
}

kalit = input("Kalitni kiriting: ")

if kalit in shaharlar:
    print(shaharlar[kalit])
else:
    print("Mavjud emas")