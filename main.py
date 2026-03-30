import random

variantlar = ["tosh", "qaychi", "qogoz"]
komp = random.choice(variantlar)

user = input("Tanlang (tosh, qaychi, qogoz): ")

print("Kompyuter:", komp)

if user == komp:
    print("Durang")
elif (user == "tosh" and komp == "qaychi") or \
     (user == "qaychi" and komp == "qogoz") or \
     (user == "qogoz" and komp == "tosh"):
    print("Siz yutdingiz!")
else:
    print("Yutqazdingiz!")
