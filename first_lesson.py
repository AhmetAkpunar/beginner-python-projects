
#shift + Tab ile tüm satırları seçip girinti oluşturabiliriz

#// ile bölme işlemi yapılırsa virgülden sonrası eklemez sadece bölümü verir
# a//b = result

# elma = 3
# muz =5

# if muz > elma:
#     print("Muz elmadan pahalıdır")
# elif elma > muz:
#     print("Elma muzdan pahalıdır")
# else:
#     print("Muz fiyatı elmaya eşittir")

#Kullanıcıdan bir sayı alın ve alınan bu sayının pozitif mi, negatif mi yoksa sıfır mı olduğunu bulunuz

# sayi = float(input("Lütfen bir sayı giriniz: "))

# if sayi > 0: print("Pozitif")
# elif sayi < 0: print("Negatif")
# else: print("Sıfır")

#Girilen metnin harflerini alt alta yazdırınız

# metin = input("Girilen metin: ")
# sayac=0

# # while sayac < len(metin):
# #     print(metin[sayac])
# #     sayac +=1

# for i in metin: print(i)

for i in range(1,100):
    if i%3 ==0 and i%4 == 0:
        print(i)
    
