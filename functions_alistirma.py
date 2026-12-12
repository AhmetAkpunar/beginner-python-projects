#Functions in python are defined using the def keyword, followed by the function name and parentheses. 
def greet(name):
    print(f"Hello, {name}!")

#greet("Ahmet")

#Verilen bir kelimeyi belirtilen kez ekrana yazdıran Python fonksiyonu yazınız.

# times = int(input("How many times do you want to repeat the word?: "))
# word = input("Please enter a word: ")

def repeat_word(word, times):
    for i in range(times):
        print(word)

#repeat_word(word, times)

#Verilen 2 sayı arasındaki tüm asal sayıları bulan Python fonksiyonunu yazınız.

# ilk_sayi =int(input("ilk sayiyi giriniz: "))
# son_sayi =int(input("Son sayiyi giriniz: "))

def asal_sayi(ilk_sayi, son_sayi):
    
    asal_sayilar =[] # Asal sayıları atacağımız container ya da list
    
    for i in range(ilk_sayi, son_sayi+1): #for döngüsü girilen ilk sayı ile son sayı arasında çalışacak
        
        if i < 2 : #En küçük asal sayı 2 olduğu için 2'en küçük sayılar pas geçmemiz gerekiyor
            continue
       
        for j in range(2, i): #Girilen sayıları 2 den itibaren kendisi hariç sayılara bölebilmeli
            if i%j ==0:
                break
                
        else: asal_sayilar.append(i) #Bulduğu sayıları container yani liste ekliyor
        
    print(f"{ilk_sayi} ile {son_sayi} arasında toplam {len(asal_sayilar)} tane asal sayı bulunuyor")
    return asal_sayilar
  
# asal_sayi_bul = asal_sayi(ilk_sayi,son_sayi)
# print(asal_sayi_bul)

#Saati saniyeye çeviren bir fonksiyon yazınız.

def hour_to_sec(saat):
    
    return saat*60*60

sonuc = hour_to_sec(15)

#print(sonuc)


# Matematik, Fizik ve Kimya derslerinin Vize ve Final ortalamalarına göre (Vize'nin %40'ı, Final'in %60'ı)
# öğrencinin derslerden hangi not ile geçtiğini veya kaldığını gösteren bir program yazınız.

# 100-85 → AA
# 84-70  → BB
# 69-55  → CC
# 54-45  → DD
# 44-0   → FF
# 45 ve üzeri GEÇER

def ortalama(vize_notu, final_notu):
    
    ortalama = (vize_notu*40 + final_notu*60)/100
    
    if ortalama <0 or ortalama >100 :harf_notu ="Geçersiz not girdiniz"
    elif ortalama <=44: harf_notu="FF dersten maalesef kaldınız!"
    elif ortalama <=54: harf_notu="DD"
    elif ortalama <=69: harf_notu="CC"
    elif ortalama <=84: harf_notu="BB"
    elif ortalama <=100: harf_notu="AA"

    return ortalama, harf_notu

ders_ortalamasi = ortalama(100,105)

print(ders_ortalamasi)