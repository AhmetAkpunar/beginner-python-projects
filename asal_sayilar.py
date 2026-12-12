
#Verilenm iki değer arasındaki asal sayıları bulma

def asal_sayi_bul(sayi1, sayi2):
    
    asal_sayi_listesi =[]
   
    for i in range(sayi1, sayi2+1):
        
            if i <2: 
             continue
         
            else:
             for j in range(2,i):
                 
                 if i%j==0: break
                 
             else: asal_sayi_listesi.append(i)
                  
    return asal_sayi_listesi

list_nmb= asal_sayi_bul(2,30)
print(list_nmb)

