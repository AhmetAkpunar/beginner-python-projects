# reduce function in python
# For loop is better in most cases
# Reduce is better for a functional approach + readability
# reduce(function, collection) = reduces elements in a collection to a single value

from functools import reduce

# def sum_of_prices(x,y): return x+y

prices = [19.99,11.99,5.57,3.99,12.88,23.55]

total = reduce(lambda x,y: x+y, prices)

#print(f"Total price: €{total}")


#numbers =[]

# def numbr_list(x):
#     for i in range(1, x+1):
#         numbers.append(i)
#     return numbers
# #print(numbr_list(6))


sayi = int(input("Enter a number:"))
sayi_listesi =[i for i in range(1,sayi+1)] #List comprehension
factorial = reduce(lambda x,y: x*y, sayi_listesi)

print(f"{sayi}! = {factorial}")