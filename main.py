from functions import add_student,view_students,check_result,update,delete_student,display_graph

student= {}
while True:
    print("\n----STUDENT MANAGER---")
    print("1. Add Student")
    print("2. View Students")    
    print("3. Check Result")    
    print("4. Update marks")
    print("5. Delete student")
    print("6. Display marks graph")
    print("7. Exit")
    choice = input("Enter your choice:")

    #add student
    if choice == "1":
        add_student(student)
      

    # view student
    elif choice == "2":
        view_students(student)
     
    #check result
    elif choice == "3":
        check_result(student)
    
    #update record
    elif choice == "4":
      update(student)


    #deleting student
    elif choice == "5":
     delete_student(student)

    #Graph for marks
    elif choice == "6":
     display_graph(student)

    #exit
    elif choice == "7":
        print("Exiting...")
        break
    else:
        print("In valid input")