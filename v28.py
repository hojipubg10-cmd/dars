parol = input("parolni kiriting")
if len(parol) >=8:
    print("parol yaroqli ✅ ")
else:
    raise ValueError("parol kamida 8 ta bolishi kerak")