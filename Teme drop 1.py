"""
#1.Suma primelor 'n' numere naturale
n=5
suma=sum(range(1,n+1))
print("Suma:",suma)   #output:

#2.Afișează toate numerele pare până la `n`
n = 10
for i in range(2, n + 1, 2):
    print(i, end=" ")     #output: 2,4,6,8,10

#3.Factorialul unui număr `n`
n = 4
fact = 1
for i in range(1, n + 1):
    fact *= i
print("Fact:",fact)     #output: 24

#4.Inversarea unui numar intreg
n = 1234
inversare = int(str(n)[::-1])
print("Inversare:",inversare)  #output: 4321
"""
#5.Cuvant palindrom
text = "ana"
este_pal=text == text[::-1]
print("este_pal:",este_pal)  # True

#6.Cel mai mare din trei numere
a=4
b=9
c=1
print("max(a,b,c):",max(a,b,c))     #output: 9

#7.Numar prim
n=7
if n<2:
    print(False)
else:
    for d in range(2, int(n**0.5) + 1):
        if n % d == 0:
            print(False)
            break
    else:
        print(True)

#8.Transformarea unei propozitii la majuscule
text = "salut lume"
print("text.upper():",text.upper())  #outpit: "SALUT LUME"

#9.Numararea vocalelor dintr un text
text ="informatica"
vocale ="aeiouăâîAEIOUĂÂÎ"
cnt=sum(1 for ch in text if ch in vocale)
print("cnt:",cnt)       #output 5

#10.Toți divizorii unui număr `n`
n=12
for d in range(1,n+1):
    if n % d==0:
        print(d,end=" ")    #output: 1,2,3,4,6,12

#11.Transformare secunde in ore:minute:secunde

timp_total=3661
h=timp_total //3600
m=(timp_total%3600)//60
s=timp_total%60
print(f"{h}:{m}:{s}")   #output: 1:1:1

#12.Suma cifrelor unui numar
n=123
s=sum(int(c) for c in str(n))
print("Suma:",sum)

#13.Sir descrescator de la "n" la 1
n=5
for i in range(n,0,-1):
    print(i,end="")     #output:5,4,3,2,1

#14.Aria unui cerc de raza "r"
r=3
import math
aria=math.pi * r**2
print(f"{aria:.2f}")      #output: 28.27

#15.Cate cuvinte sunt in propozitie
text="Ana are mere multe"
print(len(text.split()))        #output:4
           #split()- separa spatiile
           #len-numara

#16.Tabla inmultirii cu "n"
n=3
for i in range(1,11):
    print(n*i,end="")      #output:3 6 9 12 15 18 21 24 27 30

#17.suma cifre pare=suma cifre impare
n=1230
s=str()
suma_pare=sum(int(c) for c in s if int(c)%2 ==0)
suma_impare=sum(int(c) for c in s if int(c)%2==1)
print("suma_pare==suma_impare:",suma_pare==suma_impare)
      #output:False(1+3=2+0)

#18.Numar egal cu suma divizorilor sai proprii
n=28
suma_divizorilor=sum(d for d in range(1,n) if n%d==0)
print(suma_divizorilor==n)       #output:True(1+2+4+7+14=28)

#19.Litere mari si litere mici dintr un text
text="Ana Are Mere"
upper = sum(1 for c in text if c.isupper())
lower = sum(1 for c in text if c.islower())
print(f"Upper: {upper}, Lower: {lower}")
     #output:Upper: 3, Lower: 8

#20.Program care inverseaza cuvintele dintr o propozitie
text="Ana are mere"
invers= " ".join(text.split()[::-1])
print("invers:",invers)      #output: "mere are Ana"










