
# Project 4: Mini Market Basket
# Practice dictionaries and loops.
# Products and prices:
# Ask the user for 3 products.

# Calculate total price.
# Print:
# Your basket: apple, banana, milk
# Total price: 12 TL
# If a product doesn’t exist → print warning.

products = {"apple": 3, "banana": 5, "bread": 2, "milk": 4}
my_basket = []
total_price=0

for i in range(3):
    selected_product=input("Lütfen ürün ismi girin: ").lower()
    if selected_product in products:
         my_basket.append(selected_product)
         price_of_product = products[selected_product]
         total_price +=price_of_product
        
    else: print(f"Warning!-{selected_product} doesn't exist!")
    
print("Your basket includes:",", ".join(my_basket))
print("Total price is €",total_price)





    