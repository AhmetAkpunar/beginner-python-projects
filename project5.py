
# Project 5: Student Grading System
# Practice dictionaries, lists, loops, and averages.

# Ask the user for at least 3 students.

# Each student gets 3 grades.

# Store in a dictionary:

# Print each student’s average.
# Extra: Show the student with the highest average

student ={}

number_of_students= int(input("Eklenecek öğrenci sayısı: "))

for i in range(number_of_students):
    name_of_student = input("Öğrenci ismi: ")
    note_1 = int(input("Not 1 giriniz: "))
    note_2 = int(input("Not 2 giriniz: "))
    note_3 = int(input("Not 3 giriniz: "))
    grades_list = [note_1,note_2,note_3]
    student[name_of_student] = grades_list
    

highest_average=0
average=0
highest_student=""

for name, grades in student.items():
    average= sum(grades)/len(grades)
    print(f"{name}'s average {average}")
    if highest_average < average:
        highest_average = average
        highest_student = name
print(f"{highest_student} has the highest average {highest_average}")



    
