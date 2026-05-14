# 1-misol
import math

sonlar = [4, 9, 16, 25]
ildizlar = [math.sqrt(x) for x in sonlar]
print(ildizlar)

# 2-misol
sonlar = [x for x in range(51) if x % 5 == 0]
print(sonlar)

# 3-misol
sozlar = ["hello", "world", "python"]
katta = [s.upper() for s in sozlar]
print(katta)

# 4-misol
sozlar = ["car", "bike", "bus"]
teskari = [s[::-1] for s in sozlar]
print(teskari)

# 5-misol
aralash = [1, 2, 3, 4]
ikki_barobar = [x * 2 if isinstance(x, (int)) else x for x in aralash]
print(ikki_barobar)
