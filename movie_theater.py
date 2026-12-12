from functools import reduce

#Movie Management System

movie_counter=3
snack_counter=4
customer_counter=1
snack_orders = []
fees = (0.05, 0.02, 0.01)


movies ={
    "M001": {"title":"Galaxy Quest 2","genres":{"Comedy", "Sci-Fi"}, "tickets_sold": 0, 
         
             "show_times":[
                {"time":"19:30", "price": 10, "capacity": 100,"available_seats":100},
                {"time":"21:30", "price": 12, "capacity": 80,"available_seats":80}
                 ],"tickets_sold": 0
             },

     "M002": {"title":"Inception","genres":{"Action", "Sci-Fi"}, "tickets_sold": 0,
             
                 "show_times":[
                {"time":"17:30", "price": 12, "capacity": 120,"available_seats":120},
                {"time":"19:30", "price": 14, "capacity": 150,"available_seats":150}
                  ]
             },
     
     "M003": {"title":"The Godfather","genres":{"Gangster", "Crime"},  "tickets_sold": 0,
                  
                      "show_times":[
                {"time":"20:00", "price": 10, "capacity": 100,"available_seats":100},
                {"time":"23:00", "price": 12, "capacity": 120,"available_seats":120}
                          ],"tickets_sold": 0
            }
     }

snack_menu ={
    "S001": {"name": "Popcorn", "price": 5.00},
    "S002": {"name": "Cola", "price": 3.00},
    "S003": {"name": "Nachos", "price": 6.50},
    "S004": {"name": "Water", "price": 2.00}}

customers = {
    "C001": {
        "name": "Ahmet",
        "order_history": []
    }
}

def add_movie():
    
    #1-ID oluştur
    global movie_counter
    movie_counter+=1
    
    #2- Film adını al
    movie_id ="M"+str(movie_counter).zfill(3)
    title =input("Movie name: ")
    
    #3-Film türlerini al
    genres_input = input("Genres: ").split(",") 
    genres = set()
    for genre in genres_input:
        genres.add(genre.strip().title())
    
    #4-Seans listesini oluştur
    show_times=[]
    
    time_of_movie =input("Enter time: ")
    price_of_movie =float(input("Enter price: "))
    capacity = int(input("Enter capacity: "))
    available_seats = capacity
    
    show_time ={}
    
    show_time["time"] =time_of_movie
    show_time["price"] =price_of_movie
    show_time["capacity"] =capacity
    show_time["available_seats"] =available_seats
    
    
    show_times.append(show_time)
    
    adding_showtime = input("Do you want to add another showtime (yes/no): ")
    
    while adding_showtime == "yes":
        
        time_of_movie =input("Enter time: ")
        price_of_movie =float(input("Enter price: "))
        capacity = int(input("Enter capacity: "))
        available_seats = capacity
            
        #seans bilgilerinin bulunduğu dictionary 
        show_time ={} 
            
        show_time["time"] =time_of_movie
        show_time["price"] =price_of_movie
        show_time["capacity"] =capacity
        show_time["available_seats"] =available_seats
        
        
        show_times.append(show_time)
        
        adding_showtime = input("Do you want to add another showtime (yes/no): ")
        
    
    movies[movie_id] = {"title": title,"genres": genres,"show_times": show_times}


    return movie_id

def display_showtimes(show_times):
    for show_time in show_times:
        print("Showtime:", show_time["time"])
        print(f"Ticket price: ${show_time["price"]}")
        print("Capacity:",show_time["capacity"])
        print("Available seats:", show_time["available_seats"])

def display_movies():
    
    for movie_id, movie_info in movies.items():
        print(f"\n--- {movie_id} ---")
        print("Movies:", movie_info["title"])
        print("Genres:",", ".join(movie_info["genres"]))
        display_showtimes(movie_info["show_times"])
   
def remove_movie():
    movie_id = input("Enter the movie ID: ").strip().upper()
    
    if movie_id in movies:
        del movies[movie_id]
        print("Movie successfully removed.")
    else:
        print("The movie was not found")
        
def search_movie_by_genre():
    
    search_by_genre = input("Search by genre: ").strip().title()
    
    filtered_movies = list(filter(lambda item: search_by_genre in item[1]["genres"],movies.items()))

    if len(filtered_movies) > 0:
        for item in filtered_movies:
            print(f"Movie ID: {item[0]}")
            print(f"Movie name: {item[1]["title"]}")

    else:
        print("No movies found by the searched genre!")

def search_movie_by_max_price():

    ticket_price =float(input("Enter a ticket price: "))
    found = False
    
    for movie_id, movie_info in movies.items():
        
        for show_time in movie_info["show_times"]:
            
            if ticket_price >= show_time["price"]:
                found = True
                print(movie_info["title"])
                print(show_time["time"])
                
    if found == False: 
         print("No movies found!")

def add_customer():
    global customer_counter

    customer_counter += 1

    customer_id = "C" + str(customer_counter).zfill(3)

    customer_name = input("Enter customer name: ").strip().title()

    customers[customer_id] = {
        "name": customer_name,
        "order_history": []
    }

    print(f"Customer successfully added! Customer ID: {customer_id}")

    return customer_id

def display_snack_menu():
    for snack_id, snack_info in snack_menu.items():
        print(f"{snack_id} - {snack_info['name']} - ${snack_info['price']:.2f}")

def order_snacks():
    
    display_snack_menu()
    selected_snack = input("Enter the snack ID: ").strip().upper()
    
    while selected_snack in snack_menu:

        quantity = int(input("Enter quantity: "))

        snack_info = snack_menu[selected_snack]

        snack_total = quantity * snack_info["price"]

        snack_order = {
            "snack_id": selected_snack,
            "name": snack_info["name"],
            "quantity": quantity,
            "unit_price": snack_info["price"],
            "total_price": snack_total
        }

        snack_orders.append(snack_order)

        print(f"{snack_info['name']} added. Total: ${snack_total:.2f}")

        another_order = input("Do you want another snack? (yes/no): ").strip().lower()

        if another_order.lower() != "yes":
            break

        display_snack_menu()
        selected_snack = input("Enter the snack ID: ").strip().upper()

    return snack_orders

def book_ticket():

    customer_id = input("Enter customer ID: ").strip().upper()

    if customer_id in customers:
        print("Welcome:", customers[customer_id]["name"])
    else:
        print("Customer not found. Creating a new customer...")
        customer_id = add_customer()

    search_id = input("Enter the movie ID: ").strip().upper()

    if search_id in movies:
        print(f"Selected movie: {movies[search_id]['title']}")

        show_times = movies[search_id]["show_times"]
        display_showtimes(show_times)

        showtime_choice = int(input("Choose a showtime (1, 2, ...): "))

        if 1 <= showtime_choice <= len(show_times):

            selected_showtime = show_times[showtime_choice - 1]

            ticket_quantity = int(input("How many tickets do you want? "))

            if 0 < ticket_quantity <= selected_showtime["available_seats"]:

                selected_showtime["available_seats"] -= ticket_quantity
                movies[search_id]["tickets_sold"] += ticket_quantity

                ticket_total = ticket_quantity * selected_showtime["price"]

                # Snack order
                snack_orders = []

                snack_choice = input("Do you want snacks? (yes/no): ")

                if snack_choice.lower() == "yes":
                    snack_orders = order_snacks()

                # Create complete order
                order = {
                    "customer_name": customers[customer_id]["name"],
                    "movie_id": search_id,
                    "movie_name": movies[search_id]["title"],
                    "showtime": selected_showtime["time"],
                    "ticket_quantity": ticket_quantity,
                    "ticket_price": selected_showtime["price"],
                    "ticket_total": ticket_total,
                    "snack_orders": snack_orders
                }

                customers[customer_id]["order_history"].append(order)

                print("\nReservation successful!")
                print("Customer:", customers[customer_id]["name"])
                print("Movie:", order["movie_name"])
                print("Showtime:", order["showtime"])
                print("Tickets:", ticket_quantity)
                print(f"Ticket total: ${ticket_total:.2f}")

                print("\nSnack orders:")
                for snack in snack_orders:
                    print(
                        snack["name"],
                        "x", snack["quantity"],
                        f"- ${snack['total_price']:.2f}"
                    )

            else:
                print("Not enough seats available or invalid ticket quantity!")

        else:
            print("Invalid showtime selection!")

    else:
        print("Movie not found!")

def calculate_subtotal(order):

    # Ticket total
    ticket_total = order["ticket_total"]

    # Snack total
    snack_total = reduce(
        lambda total, snack: total + snack["total_price"],
        order["snack_orders"],
        0
    )

    # Calculate subtotal
    subtotal = ticket_total + snack_total

    return subtotal

def apply_fees(total, fees, index=0):

    if index == len(fees):
        return total

    new_total = total * (1 + fees[index])

    return apply_fees(new_total, fees, index + 1)

def checkout(order):

    if order is None:
        print("No order available for checkout!")
        return

    subtotal = calculate_subtotal(order)
    final_total = apply_fees(subtotal, fees)
    
    print("\n========== MOVIE THEATER RECEIPT ==========")
    
    print(f"Customer: {order['customer_name']}")
    print(f"Movie: {order['movie_name']}")
    print(f"Showtime: {order['showtime']}")

    # Tickets
    print("\nTICKETS")
    ticket_description = f"{order['ticket_quantity']} x Ticket"
    print(f"{ticket_description:<25} ${order['ticket_total']:>8.2f}")
    
    # Snacks
    print("\nSNACKS")

    for snack in order["snack_orders"]:
        snack_description = f"{snack['quantity']} x {snack['name']}"
        print(f"{snack_description:<25} ${snack['total_price']:>8.2f}")

    # Calculate fees
    service_fee = subtotal * fees[0]
    after_service = subtotal + service_fee

    booking_fee = after_service * fees[1]
    after_booking = after_service + booking_fee

    city_tax = after_booking * fees[2]

    # Print payment summary
    print("\n-------------------------------------------")
    print(f"{'Subtotal':<25} ${subtotal:>8.2f}")
    print(f"{'Service fee (5%)':<25} ${service_fee:>8.2f}")
    print(f"{'Booking fee (2%)':<25} ${booking_fee:>8.2f}")
    print(f"{'City tax (1%)':<25} ${city_tax:>8.2f}")
    print("-------------------------------------------")
    print(f"{'FINAL TOTAL':<25} ${final_total:>8.2f}")
    print("===========================================")

def display_customer_history():

    customer_id = input("Enter customer ID: ").strip().upper()

    if customer_id not in customers:
        print("Customer not found!")
        return

    customer = customers[customer_id]

    print("\n========== CUSTOMER ORDER HISTORY ==========")
    print(f"Customer: {customer['name']}")
    order_history = customer["order_history"]
    
    if len(order_history) == 0:
        print("No orders found!")
        return

    for index, order in enumerate(order_history, start=1):
        print(f"\nOrder #{index}")
        print(f"Movie: {order['movie_name']}")
        print(f"Showtime: {order['showtime']}")
        print(f"Tickets: {order['ticket_quantity']}")
        print(f"Ticket total: ${order['ticket_total']:.2f}")
        print("Snacks:")

        if len(order["snack_orders"]) == 0:
            print("No snacks ordered.")
        else:
            for snack in order["snack_orders"]:
                print(
                    f"{snack['quantity']} x {snack['name']} "
                    f"- ${snack['total_price']:.2f}"
                )

        print(f"Subtotal: ${calculate_subtotal(order):.2f}")
        print("-------------------------------------------")

def movie_popularity_report():

    movie_data = list(map(
    lambda item: (item[1]["title"], item[1]["tickets_sold"]),
    movies.items()
))
    movie_data.sort(key=lambda item: item[1], reverse=True)
    print("\n========== MOVIE POPULARITY REPORT ==========")

    for index, movie in enumerate(movie_data, start=1):
        print(f"{index}. {movie[0]} - {movie[1]} tickets sold")

def main():
    while True:
        print("\n========== MOVIE THEATER BOOKING SYSTEM ==========")
        print("1. Add Movie")
        print("2. Display Movies")
        print("3. Remove Movie")
        print("4. Search Movie by Genre")
        print("5. Search Movie by Maximum Price")
        print("6. Add Customer")
        print("7. Book Ticket")
        print("8. Display Snack Menu")
        print("9. Customer Order History")
        print("10. Movie Popularity Report")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_movie()
        elif choice == "2":
            display_movies()
        elif choice == "3":
            remove_movie()
        elif choice == "4":
            search_movie_by_genre()
        elif choice == "5":
            search_movie_by_max_price()
        elif choice == "6":
            add_customer()
        elif choice == "7":
            book_ticket()
        elif choice == "8":
            display_snack_menu()
        elif choice == "9":
            display_customer_history()
        elif choice == "10":
            movie_popularity_report()

        elif choice == "0":
            print("Thank you for using our system!")
            break
        else:
            print("Invalid selection! Please try again.")
    
    
main()