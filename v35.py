musbat = 0
manfiy = 0

while True:
    son = int(input("Son kiriting (0 - to'xtatadi): "))

    if son == 0:
        break
    elif son > 0:
        musbat += 1
    else:
        manfiy += 1

print("Musbat sonlar soni:", musbat)
print("Manfiy sonlar soni:", manfiy)