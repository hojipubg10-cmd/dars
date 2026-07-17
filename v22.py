sozlar = []

for i in range(5):
    soz = input(f"{i+1}-so'zni kiriting: ")
    sozlar.append(soz)

sozlar.sort(key=len, reverse=True)

print("Saralangan so'zlar:")
print(sozlar)