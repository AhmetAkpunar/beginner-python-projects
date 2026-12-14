
#function and lambda - map and filter

#print(5* "5")

def tanitim():
    print("İsim: Ahmet\nMemleket: Elazığ")
    
# tanitim()
# tanitim()

def isaret(n):
    if n > 0 :print("pozitif")
    elif n < 0: print("negatif")
    else: print("sıfır")
    
# isaret(20)
# isaret(-12)
# isaret(0)

def alan(yaricap):
    """Dairenin alanıı döndürür"""
    
    return 3.14 * yaricap **2

# print(alan(2))
# print(alan.__doc__)
# print("Name of the function: ", alan.__name__)

def indirim(fiyat, oran=10):
    
    return fiyat - (fiyat*oran/100)

# print(indirim(100,20))
# print(indirim(100,35))

kare = lambda x : x**2
# print(kare(5))

kup_sayi = lambda x : x**3

# print(kup_sayi(5))
# print(kup_sayi(3))

ilk_harf = lambda harf : harf[0]

# print(ilk_harf("ahmet"))

#sorted ve lambda örneklerine bak
# [*map()] = listeye çevirir bir map'i'

import math

sayilar =[9,16,25,36,64]

#print(list(map(lambda x: x**0.5,sayilar)))

# print(math.sqrt(9))

["ahmet","ali","ayse"]

#print(list(map(lambda harf : str(harf).title(), ["ahmet","ali","ayse"])))

# print(list(map(lambda x : x[1]<100, [("kalem",5),("çanta",200),("defter",20)])))

# print(list(filter(lambda x : x[1]<100, [("kalem",5),("çanta",200),("defter",20)])))

from functools import reduce

#En küçük sayı bul
try:
    print(reduce(lambda x,y : x if x <y else y, [8,3,11,5]))
except:
    print("Bir hata oluştu")




