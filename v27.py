
with open("sonlar.txt", "w") as fayl:
    for i in range(2, 21, 2):
        fayl.write(str(i) + "\n")

yigindi = 0

with open("sonlar.txt", "r") as fayl:
    for qator in fayl:
        yigindi += int(qator)

print("Yig'indi:", yigindi)