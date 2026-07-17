import random
son = random.randint(1,100)
count = 0
while count < 5:
    count+=1
    taxmin = int(input("son kiriting"))

    if son == taxmin:
        print(f"{count} ta urunishda topdingiz {son}")
    if taxmin > son:
        print("kichikroq")
    if taxmin < son:
        print("kattaroq")
    else:
        print(f"urunishiz tugadi son ese {son}") 