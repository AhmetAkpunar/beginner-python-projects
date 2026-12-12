
secret_number =7
counter =0

while True:
    counter +=1
    number = int(input("Enter a number:"))
    
    if number == secret_number: print(f"You found the number total {counter} tries. Congrats!")
    else:print("Try again :(( ")
    
