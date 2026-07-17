def greet(ism, til="uz"):
    if til == "uz":
        print(f"Salom, {ism}!")
    elif til == "en":
        print(f"Hello, {ism}!")
    elif til == "ru":
        print(f"Привет, {ism}!")
    else:
        print("Noma'lum til")

greet("Ali")
greet("John", "en")
greet("Ivan", "ru") #chatgp blan 😂 faqat 1tasi