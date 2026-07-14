import matplotlib.pyplot as plt

#to add a new student
def add_student(student):
   name = input("Enter student name:")
   marks = int(input("Enter marks:"))
   student[name] = marks  #key pair
   print(f"{name} successfully Added")

#to view students
def view_students(student):
   if not student:
        print("No student found")
   else:
        for name , marks in student.items():
         print(f"{name} obtained : {marks} marks") 

#to check results
def check_result(student):
     name = input("Enter student name:")
     if name in student:
            marks = student[name]
            if(marks>=90 and marks<=100):
                   status = "A+"
            elif(marks>=80 and marks<=90):
                   status = "A"
            elif(marks>=70 and marks<=80):
                   status = "B"
            elif(marks>=60 and marks<=70):
                   status = "C"
            elif(marks>=50 and marks<=60):
                   status = "D"
            elif(marks<50):
                print("FAIL")
            print(f"Marks obtained: {marks}\nGrade: {status}")
           
     else:
        print("Student not found")

#updating student's marks
def update(student):
    name = input("Enter student name:")
    if name in student:
       marks = int(input("Enter new marks:"))
       student[name] = marks
       print(f"{name}'s marks updated succsessfully")
    else:
        print("Student not found")
    
#deleting student
def delete_student(student):
    name = input("Enter student name: ")

    if name in student:
        del student[name]
        print(f"{name} deleted successfully.")
    else:
        print("Student not found.")

#for makrs graph
def display_graph(student):

    if len(student) == 0:
        print("No student records found.")
        return

    names = list(student.keys())
    marks = list(student.values())

    plt.figure(figsize=(8,5))
    plt.bar(names, marks)

    plt.title("Student Marks")
    plt.xlabel("Students")
    plt.ylabel("Marks")
    plt.ylim(0,100)

    plt.show()
   
