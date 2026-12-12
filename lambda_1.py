
result = lambda x: x+10

# print(result(9))

exponential = lambda x : x**2

# print(exponential(5))

check_the_sign = lambda x: "positive" if x>0 else "Negative"

# print(check_the_sign(58))
# print(check_the_sign(-5))

#map function iki parametre alır map(function(), parameter)

def multiply_by_five(x):
    return x*5

numbers =[5,6,8,9]
result = map(multiply_by_five,numbers)
#print(list(result))

#Lambda ile yapalım

result_lambda = map(lambda x :x*5, numbers)
print(list(result_lambda))

#############################################################################

#Other version the long version
result_list =[]
for item in numbers: result_list.append(multiply_by_five(item))
#print(result_list)

#List comprehension vrsion
result_comp =[multiply_by_five(item) for item in numbers]
#print(result_comp)

