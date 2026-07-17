from functools import reduce
royhat = []
for i in range(5):
    son = int(input("son:"))
    royhat.append(son)
katta = reduce(lambda a,b: a if a> b else b,royhat)
kichik = reduce(lambda a,b: a if a< b else b,royhat)
print(f"kattasi {katta}  kichigi esa {kichik}")