
#Your Favorite Movie Lists

movie_list =[]

for i in range(3):
    
    movie = input("Enter your favorite movie name:")
    movie_list.append(movie)
    
print(f"Your total number of movies:{len(movie_list)}\nYour favorite movies: {movie_list}")
print(f"Your first movie: {movie_list[0]}")
print(f"Your last movie: {movie_list[-1]}")

print("I'm learning git and github")