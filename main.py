#1
a = int(input("1-sonni kiriting: "))
b = int(input("2-sonni kiriting: "))

if a > b:
    print(f"{a} soni {b} sonidan katta.")
elif a < b:
    print(f"{a} soni {b} sonidan kichik.")
else:
    print("Ikkala son teng.")
#2
yosh = int(input("Yoshingizni kiriting: "))

if yosh >= 18:
    print("Balogat yoshiga yetgansiz.")
else:
    print("Balogat yoshiga yetmagansiz.")
#3
x = int(input("1-sonni kiriting: "))
y = int(input("2-sonni kiriting: "))

if x > 0 and y > 0:
    print(True)
else:
    print(False)
#4
ism = input("Ismingizni kiriting: ")
yosh = int(input("Yoshingizni kiriting: "))

if ism == "Ali" and yosh > 18:
    print("Xush kelibsiz, Ali!")
else:
    print("Shartlarga togri kelmaysiz.")
#5
n = int(input("Nechta son kiritmoqchisiz? "))

sonlar = []
for i in range(n):
    son = float(input(f"{i+1}-sonni kiriting: "))
    sonlar.append(son)

ortalama = sum(sonlar) / len(sonlar)
print("Ortacha qiymat:", ortalama)
