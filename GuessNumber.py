print ("Keling o'yin o'ynaymiz. 0'yinda men o'ylagan raqamni topishingiz kerak!. Qani boshladik")

import random
c = random.randint(1,9)

a = (input("Men o'ylagan raqamni topib ko'ring! 1 dan 9 gacha: "))
while not a.isdigit():
    print("Faqat son kiriting!")
    a = (input("Men o'ylagan raqamni topib ko'ring! 1 dan 9 gacha: "))
    exit

if  int(a) > c:
    print("Adashdingiz, men o'ylagan son kichikroq edi")
    if int(a) > c:
       a = (input("Yana harakat qiling! urinishlar soni 1 ta: "))

if int(a) < c:
    print("Adashdingiz, men o'ylagan son kattaroq edi")
    if int(a) < c:
       a = (input("Yana harakat qiling! urinishlar soni 1 ta: "))

print (f"Komputer {c} ni o'ylagan edi")
if int(a) == c:
    print("Ajoyib, Yutdingiz")
else:
    print("Yutqadingiz!")