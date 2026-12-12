
#Kullanıcıdan alınan key ve value ların tek dictionary içinde iki farklı listede görüntüleme
#Çalışan listesi: {'name': ['Jack', 'Dave'], 'age': [34, 39]}

employee = {"name":[],"age":[]}

employee.keys()

calisan_sayisi = int(input("Girilecek çalışan sayısı: "))
    
for i in range(calisan_sayisi):
    
    calisan_ismi = input("Çalışan ismi: ")
    employee["name"].append(calisan_ismi)
    calisan_yasi = int(input("Çalışan yaşı: "))
    employee["age"].append(calisan_yasi)
    
print("Çalışan listesi:", employee)

