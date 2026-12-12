#Lambda and map function together
#map(function, list)

list1=[6,9,4]
list2=[16,29,44,55, 68]

result_sum = map(lambda x,y : x+y, list1,list2)
#print(list(result_sum))

result_multiply = map(lambda x,y : x*y, list1,list2)
#print(list(result_multiply))

#Conditions if/else with map
#filter take also two parameters

result_even_or_odd = map(lambda x : "Even" if(x%2==0) else "Odd", list2)
result_even =filter(lambda x: x%2==0, list2)
result_odd = filter(lambda x: x%2!=0, list2)

# print(list(result_odd))

list_cities =["İstanbul","Amsterdam","Utrecht","Rotterdam"]

result_longest_name = filter(lambda x: len(x)>7,  list_cities)

#print(list(result_longest_name))

cumle_list=["A","H","M","E","T"]
resut_siralama = sorted(cumle_list, reverse=True)
print(resut_siralama)


