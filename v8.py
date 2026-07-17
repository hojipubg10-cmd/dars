yil = int(input("yilni kiriting"))

if yil % 4 == 0 or yil % 400 == 0 and yil  % 100 != 0:
    print("kabisa yili")
else:
    print("kabisa yili emas")