
# ## 1

# i = 1
# while i <= 20:
#     print(i)
#     i += 1
    
    
    
    
    
    
# ## 2
    
    
# i = 20
# while i >= 1:
#     print(i)
#     i -= 1
    
    
    
    
    
# # 3
    
# i = 2
# while i <= 50:
#     print(i)
#     i += 2
    
    
    
    
    
    
    
# ## 4
    
    
# i = 1
# while i <= 10:
#     print(7 * i)
#     i += 1
    
    
    
# ### 5
    
    
    
# i = 1
# yigindi = 0

# while i <= 100:
#     yigindi += i
#     i += 1

# print(yigindi)


# ## 5


# i = 1
# while i <= 100:
#     if i % 5 == 0:
#         print(i)
#     i += 1
    
    
    
    
# ### 6
    
    
# parol = input("Parolni kiriting: ")

# while parol != "python123":
#     parol = input("Parol noto'g'ri. Qayta kiriting: ")

# print("Parol to'g'ri!")



# ### 7


# parol = ""
# i = 0

# while i < 3:
#     parol = input("Parolni kiriting: ")

#     if parol == "python123":
#         print("Parol to'g'ri!")
#         break
#     else:
#         print("Parol noto'g'ri!")

#     i += 1

# if i == 3 and parol != "python123":
#     print("Akkaunt bloklandi!")
    
    
    
    
    
    
# ### 8
    
    
# parol = ""
# i = 0

# while i < 3:
#     parol = input("Parolni kiriting: ")

#     if parol == "python123":
#         print("Parol to'g'ri!")
#         break
#     else:
#         print("Parol noto'g'ri!")

#     i += 1

# if i == 3 and parol != "python123":
#     print("Akkaunt bloklandi!")                    
    
    
    
    
# #### 9 bankomat
    
    
    
# balans = 100

# while True:
#     print("Balans:", balans)
#     pul = int(input("Pulingizni yechishingiz mumkin (0 - chiqish): "))

#     if pul == 0:
#         break
#     elif pul > balans:
#         print("Balansda yetarli pul yo'q!")
#     else:
#         balans -= pul
#         print("Pul yechildi!")

# print("Kartada pulingiz qolmadi.")



# ### 10


# import random

# son = random.randint(1, 100)
# i = 0

# while True:
#     taxmin = int(input("Sonni toping: "))
#     i += 1

#     if taxmin == son:
#         print("Topdingiz!")
#         print("Urinishlar soni:", i)
#         break
#     elif taxmin < son:
#         print("Kattaroq")
#     else:
#         print("Kichikroq")    


# # ig


































####################################        O'TA KATTA AMALYOT        ####################################







# print("mening ismim  ali")

# print("Men 16 yoshdaman")

# print("Namangandanman")









# ism = "muhammadali"
# yosh = 15
# print(f"ismim  {ism}, yoshim {yosh}")










# a = 7

# b = 5

# print(a+b)

# print(a-b)

# print(a*b)













# lulu = input("Isminigizni kiriting: ")

# print(f"Salom {lulu}")












# a = int(input("Sonni kiriting: "))

# b = int(input("2 Sonni kiriting: "))

# print(f"siz aytgan son {a+b} bo'ldi")












# a = int(input("Yilingizni kiriting: "))

# eski_yil = 2026

# yangi_yil = eski_yil - a

# print(f"Siz {yangi_yil} yowdasiz")














# for i in range(1,20):
#     if i % 2:
#         print(f"{i} Toq son ")
#     else:
#         print(f"{i} juft son ")
















# jurnal = {10,
#           5,
#           15}


# eng_yuqori_ball = min(jurnal)
# eng_pas_ball = max(jurnal)
# print(f"Eng yuqori ball {eng_yuqori_ball}, Eng past ball {eng_pas_ball}")









# baho = int(input("Baho kiriting: "))

# if baho >= 5 :
#     print("Alo")
    
# elif baho == 4 :
#     print("Yaxwi")
    
# else :
#     print("yomon")    













# for i in range(1,11):
#     print(i)















# for i in range(1, 31):
#     if i % 3 == 0:
#         print(i)  















# i = 2
# while i <= 10:
#     print(i)
#     i += 2















# yigindi = 0
# son = 1

# while son <= 10:
#     yigindi += son
#     son += 1

# print(yigindi)













# son = 5

# while son >= 1:
#     print(son)
#     son -= 1

# print("Start!")
















# mevalar = ["olma", "anor", "uzum"]

# print(mevalar[0])

# mevalar.append("taxir xurmo")

# print(mevalar)















# baholiii = [5, 4, 5, 3]

# print("Yig'indi:", sum(baholiii))
# print("Soni:", len(baholiii))












