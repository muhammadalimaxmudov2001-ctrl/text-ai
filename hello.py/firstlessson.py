# print("hello world!")


# Variable
# data type
# print
# f string
# operator.......

############

# ism ="Ali" 
# yosh =20
# baland =1.75
# talaba =True

# yangi_yosh = yosh +1
# print(f"Mening yoshim {yosh} da , keyingi yili men {yangi_yosh} ga to'laman")

#####################
# pul=20
# print(pul * 2)
# print(pul * 2) #ko'paytirish
# print(pul / 2) # bo'lish
# print(pul - 5) # ayrish

# print(pul // 6) #butun bo'lish
# print(pul % 6) # qoldiqni aniqlash
# print(pul ** 2) #darajali ko'paytirish

############  TAQQOSLASH OPERATORI

# pul = 20
# print(pul == 30)
# print(pul !=20)
# print(pul >10)
# print(pul <10)
# print(pul >=20)
# print(pul <=20)


## input

# ism = input("Ismingizni kiriting:")
# print(f"Salom {ism}")

# yosh = input("yoshingizni kiriting:")
# print(f"aha {yosh}")

# boy = input("bo'yingizni kiriting:")
# print(f"Boldi o'zimmiz siz bilan bog'lanamiz {ism}")


### 
# string = matn
# intager = raqam
# input doyimo malumotlarni string korinishida oladi\

# yosh2 = int(input("Yoshingizni kiriting: "))

# print(type(yosh2))

# print(f"Siz {yosh2} yoshdasiz ")

##########    SECOND LESSON!    #############
#   WE DID PRACTISE!

##########    3- LESSON!    #############   IF/ELIF/ELSE  (AGAR)

# baho = int(input("Bahoni kiriting: "))

# if baho >= 90:
#     print("A'lo")
# elif baho >= 70:
#     print("Yaxshi")    
# elif baho >= 50:
#     print("Qoniqarli")
# else:
#     print("Juda yomon")


### and/or/not

# oylik = int(input("Oylik qancha olissan: "))

# if oylik >500 and oylik <= 1000:
#     print("Narmanniy ekan Ali")
# elif oylik >1000 and oylik <= 2000:
#     print("Jaan dostuuum")
# else :
#     print("eee bor man san bn ownamasma")
    
#######   OR
    
# oylik = int(input("Oylik qancha olissan: "))

# if oylik >500 and oylik <= 1000:
#     print("Narmanniy ekan Ali")
# elif oylik >1000 or oylik <= 2000:
#     print("Jaan dostuuum")
# else :
#     print("eee bor man san bn ownamasma")


#############      4 - LESSON      #############

### FOR

# for raqam in range(1, 100):
#     print(raqam)
    
    # an", "shaftoli"]
# for meva in mevalar:
#     print(meva)

    
# ###

# for raqam in range(2, 100 ,2): # JOY TAWAYDI    
#     print(raqam)


# DATA TYPE: list / royhat / (index)

# mevalar = ["olma", "anor","ban



############ 5-Leeson ############


# son = 1
# while son <= 100:
#     print(son)
    
#     son = son +1




######

# parol = 1234

# kiritilgan_parol = int(input("Parolni kiriting:"))



# while kiritilgan_parol == parol:
#     print("tog'ri")




# kiritilgan_parol = ""
# while kiritilgan_parol != 1234:
#     kiritilgan_parol = int(input("Parolmi kiriting: "))
    
#     if kiritilgan_parol != 1234:
#         print("Noto'g'ri")
        
# print("To'g'ri")




################



# konfet = 10

# while konfet > 0: #konfet 0 dan katttami? True qaytsa while to'xtamaydi./ False qaytsa toxtaydi
#     konfet -= 1
#     print("Konfet yedim")
    
# print("II tugap qoldi aba uzur")    






# konfet = 10

# while konfet > 0: #konfet 0 dan katttami? True qaytsa while to'xtamaydi./ False qaytsa toxtaydi
#     konfet -= 1
#     print("Konfet yedim")
    
#     if konfet ==5:
#         print("Onam: Buldi qil mexmonlagayam qosin!")
#         break # Bowqasi contenue









##########     IMPORT    ###########



# import random

# urunishlar = 0

# random_son = random.randint(1,10)

# while True:
#     taxmin = int(input("1 dan 10 gacha son berkitganman topinchi: "))
#     urunishlar += 1
    
#     if taxmin == random_son:
#         print("Malades ukajonim topdii!")
#         print(f"Vay vo topginingcha {urunishlar} ta son yozdinga tobaaa")
#         break
#     elif taxmin < random_son:
#         print("Kattaroq son kiririt!: ")
  
    
#     else:
#         print("Kichikroq son kirit: ")







################### TURTLE ##########################


# import turtle

# t = turtle.Turtle()

# t.shape("turtle")

# t.speed(1)

# for i in range(4):
#     t.forward(100)
#     t.right(90)
    
# turtle.done()    









### ranglii ###


# import turtle

# t = turtle.Turtle()

# t.shape("turtle")

# t.speed(1)

# colors = ["red", "blue", "green", "yellow"]

# for i in range(1000):
#     t.color(colors[i % 5])
#     t.forward(1 * 2)
#     t.right(91)

# turtle.done




#### JUDA GOZAL ####



# import turtle

# t = turtle.Turtle()

# t.shape("turtle")

# t.speed(0)

# colors = ["red", "blue", "green", "yellow"]

# for i in range(1000):
#     t.color(colors[i % 4])
#     t.forward(i * 2)
#     t.right(91)


# turtle.done()









#### Bowqacha go'zal

# import turtle

# t = turtle.Turtle()

# t.shape("turtle")

# t.speed(0)

# colors = ["red", "blue", "green", "yellow", "purple"]

# for i in range(36):
#     t.color(colors[i % 5])
#     t.circle(200)
#     t.right(10)


# turtle.done()










##### BAYROQLAR #####


# import turtle

# screen = turtle.Screen()

# screen.bgcolor("red")

# t = turtle.Turtle()

# t.shape("turtle")

# t.speed(0)
# t.pensize(3)
# t.color("orange", "gold")

# t.penup()
# t.goto(31, 50)
# t.begin_fill()

# for point in range(5):
#     t.forward(100)
#     t.right(144)
#     t.forward(100)
#     t.left(72)
# t.end_fill()

# t.penup()
# t.goto(0, -170)
# t.color("White")
# t.write("Vietnam", align="center", font=("Arial", 26, "bold"))
# t.hideturtle()
# turtle.done()    












