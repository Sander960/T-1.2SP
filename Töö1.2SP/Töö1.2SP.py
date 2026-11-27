#Variant 1 Ruut, ristkülik ja ring.

import math # "import * from math" kirjutasin ümber: import math ja jätan ainult ühe import math üles kuna rohkem pole vaja.

print("Ruudu karakteristikud")
a= int(input("Sisesta ruudu külje pikkus => ")) # tahetakse numbrit sisestada siis lisasin int() juurde
S= a**2
print("Ruudu pindala", S)
P= 4*a
print(f"Ruudu ümbermõõt, {P}")

di= a*math.sqrt(2)

print("Ruudu diagonaal", round(di,2))
print()
print("Ristküliku karakteristikud")
b=int(input("Sisesta ristküliku 1. külje pikkus => ")) # tahetakse numbrit sisestada siis lisasin int() juurde
c=int(input("Sisesta ristküliku 2. külje pikkus => ")) # tahetakse numbrit sisestada siis lisasin int() juurde
S= b*c
print("Ristküliku pindala", S)
P= 2*(b+c) # lisasin korrutise märgi
print("Ristküliku ümbermõõt", P)
di= math.hypot(b, c)
print(f"Ristküliku diagonaal, {di:.1f}") #parandasin et vastus tuleks komaarvuga
print()
print("Ringi karakteristikud")
r= int(input("Sisesta ringi raadiusi pikkus => ")) # lisasin int()
d= 2*r
print("Ringi läbimõõt", d)
S= math.pi*r**2
print(f"Ringi pindala, {S:.2f} ") # lisasin komaarvuga vastuse
C= 2*math.pi*r # impordib math siis peab pi ette lisama math ehk math.pi
print(f"Ringjoone pikkus, {C:.2f}") #komaarvuga vastus

#Variant 2: Kuup, risttahukas ja silinder

print("Kuubi karakteristikud")
a=int(input("Sisesta kuubi serva pikkus => ")) #lisasin int
V=a**3
print("Kuubi ruumala", V)
S=6*a**2 # Korrutamise märk 6 ja a vahele
print("Kuubi täispindala", S) #Jutumärgi parandus
d=a*math.sqrt(3) # parandasin math.sqr ära math.sqrt et t oli puudu
print("Kuubi ruumdiagonaal", round(d,2))
print()
print("Risttahuka karakteristikud") #kustutasin üleliigse )
a=float(input("Sisesta risttahuka pikkus => ")) #lisasin a, b ja c väärtustele float ja lisasin iga rea lõppu ).
b=float(input("Sisesta risttahuka laius => "))
c=float(input("Sisesta risttahuka kõrgus => "))
V=a*b*c
print("Risttahuka ruumala", V)
S=2*(a*b+b*c+a*c)
print("Risttahuka täispindala", S) #lisasin koma peale jutumärke
d=math.sqrt(a**2+b**2+c**2) #peab olema kaks * et oleks astmes
print("Risttahuka ruumdiagonaal", round(d,2)) #lõpetasin print ))
print()
print("Silindri karakteristikud")
r=float(input("Sisesta silindri raadius => ")) # Asendasin topelt ülakomad jutumärkidega ja lisasin float input ette
h=float(input("Sisesta silindri kõrgus => "))
V=math.pi*r**2*h #mitte lihtsalt pi vaid math.pi ja eemaldasin () ning lisasin r**2
print("Silindri ruumala", round(V,2))
S=2*math.pi*r*h #samamoodi pi asemel kirjutasin math.pi ja eemaldasin ()
print("Silindri külgpindala", round(S,2))

#Variant 3: Täisnurkne kolmnurk, võrdkülgne kolmnurk ja kera.

print("Täisnurkse kolmnurga karakteristikud")
a=float(input("Sisesta 1. kaateti pikkus => ")) #lisasin float
b=float(input("Sisesta 2. kaateti pikkus => ")) #lisasin float
c=math.sqrt(a**2+b**2) # lisasin topelt tärnid ühe tärni asemel a 2 ja b 2 vahele
print("Hüpotenuus", round(c,2))
S=a*b/2
print("Pindala", S) #ülakoma asendain jutumärgiga
P=a+b+c
print("Ümbermõõt", round(P,2))
print()
print("Võrdkülgse kolmnurga karakteristikud") #eemaldasin liigse )
a=int(input("Sisesta külje pikkus => ")) #lisasin int
P=3*a #korrutus märk puudus
print("Ümbermõõt", P)
h=a*math.sqrt(3)/2 #üks sulg kõib nr 2 taha
print("Kõrgus", round(h,2)) #jutumärk puudu
S=a**2*math.sqrt(3)/4 #muutsin valemi õigeks
print("Pindala", round(S,2)) #puudus lõpust üks )
print()
print("Kera karakteristikud")
r=float(input("Sisesta kera raadius => ")) #Lisasin float ja ülakomad asendasin jutumärkidega ja eemaldasin liigse )
V=4/3*math.pi*r**3 #puudus math.pi ja kustutasin () math pi tagant
print("Kera ruumala", round(V,2))
S=4*math.pi*r**2 #puudus korrutus märk ja "math."pi ees kustutasin () math pi tagant
print("Kera pindala", round(S,2)) #puudus )

#Variant 4 Trapets, romb ja koonus.

print("Trapetsi karakteristikud")
a=float(input("Sisesta trapetsi 1. aluse pikkus => ")) #lisasin float
b=float(input("Sisesta trapetsi 2. aluse pikkus => ")) #lisasin float
h=float(input("Sisesta trapetsi kõrgus => ")) #puudus )
S=(a+b)/2*h
print("Trapetsi pindala", round(S,2))
m=(a+b)/2
print("Trapetsi kesklõik", round(m,2)) #asendasin ülakoma jutumärgiga ja lisasin round(m,2))
print()
print("Rombi karakteristikud") #kustutasin üleliigse )
d1=float(input("Sisesta rombi 1. diagonaal => ")) #lisasin d1 float kuna d2 oli juba olemas
d2=float(input("Sisesta rombi 2. diagonaal => "))
S=(d1*d2)/2
print("Rombi pindala", round(S,2)) #puudus jutumärk ja lisasin round(S,2))
a=math.sqrt(d1**2+d2**2)/2 #parandasin valemi ära
print("Rombi külg", round(a,2)) # lisasin koma
P=4*a #korrutusmärk puudu
print("Rombi ümbermõõt", round(P,2)) #lisasin )
print()
print("Koonuse karakteristikud")
r=float(input("Sisesta koonuse raadius => ")) #asendasin ülakomad jutumärkidega ja lisasin float
h=float(input("Sisesta koonuse kõrgus => "))
l=math.sqrt(r**2+h**2)
print("Koonuse moodustaja", round(l,2))
V=(1/3)*math.pi*r**2*h #puudus "math." pi ees ja kustutasin () pi eest
print("Koonuse ruumala", round(V,2)) #lisasin )