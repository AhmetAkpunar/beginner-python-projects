
# def deneme(sayi=10):
#     return sayi

# print(deneme(20))

#args içindeki değerler tuple olarak tutulur

# def isim_birlestirme(*args):
    
#     return "-".join(args)

# sonuc = isim_birlestirme("Ahmet","Can","Yılmaz")

# print(sonuc)
# print(type(sonuc))

# def my_name(**kwargs):
#     print("My lastname is "+ kwargs["lastname"])
    
# tipi = my_name(name="Ahmet",lastname="Akpunar")
# print(type(tipi))

#return ile bir değer döndürebiliyorken print ile sadece ekrana çıktı alırız
#return ile döndürdüğümüz değeri tekrar tekrar kullanabiliriz 

#Recursion
# #Factorail
# def fac(n):
    
#     if(n==0 or n==1):
#         return 1
#     else:
#         return n * fac(n-1)
    
# print(fac(5))

# #fibonacci serie
# def fib(n):
#     if(n<=0):
#         return 0
#     elif(n==1):
#         return 1
#     else:
#         return fib(n-1)+fib(n-2)
# for item in range(10):
#     print(fib(item), end=" ")
    
#sum recursion

def sum_recursion(n):
    
    if(n>0):
        result = n + sum_recursion(n-1)
        #print(result)
    else:
        result = 0
    return result

print(sum_recursion(10))
