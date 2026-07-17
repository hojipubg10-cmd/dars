a = float(input("1-tomonni kiriting: "))
b = float(input("2-tomonni kiriting: "))
c = float(input("3-tomonni kiriting: "))

if a + b > c and a + c > b and b + c > a:
    print("Uchburchak tuzish mumkin.")
else:
    print("Uchburchak tuzish mumkin emas.")