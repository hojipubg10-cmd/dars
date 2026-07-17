
n = int(input("son kiriting"))
toq = 1
for i in range(n):
    if i % 2 == 1:
        toq *= i
        
print(toq)
