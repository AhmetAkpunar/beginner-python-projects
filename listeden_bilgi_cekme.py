
#List den bilgi yazdırma

# students =["Ali","Ayşe","Mehmet"]
# ages = [14,15,14]

# for i in range(len(students)):print(f"{students[i]} - {ages[i]}")

# number_list=[]

# for i in range(0,21):
    
#     if i%2==0:
#         sayi_karesi = i**2
#         number_list.append(sayi_karesi)
#         i+=1
# print(number_list)

# students =["Ali","Zeynep","Ali","Fatma"]
# set_student= set(students)

#Kullanıcı cümle iste

sentence = "Ahmet is ahmet  but is not a    powerful ahmet".lower()

#input("Lütfen bir cümle giriniz: ")
#print("total char numbers: ", len(sentence.replace(" ","")))

numb_words = sentence.split()
# print("Number of words:", len(numb_words))
#print(numb_words)
# print("Unique words:", set(numb_words))
# print("number of unique words:",len(set(numb_words)))

longest_word =""

for i in numb_words:
    if len(longest_word) < len(i):
        longest_word = i
#print("The longest word is:",longest_word)

print(sentence.replace(" ","")) 



print(len(sentence.replace(" ","")))
print(len(sentence))
