students = []

while True:
    print("\n==== student management system ====")
    print("1. add student")
    print("2. view student")
    print("3. serach student")
    print("4. exit")

    choice = input("enter your choice:- ")

    #add student
    if choice == "1":
        name = input("enter student name:- ")
        marks = int(input("enter marks:- "))

        student = {
            "name": name,
            "marks": marks
        }

        students.append(student)
        print("student added successfully")


    #view student
    elif choice == "2":
        if  len(students) == 0:
            print("no  students found")
        else:
            print("\n student list")
            for s in students:
                print(f"name: {s["name"]}, marks: {s["marks"]}")
    
    #search student (loop else use)
    elif choice == "3":
        search_name = input("enter name to search:- ")

        for s in students:
            if s["name"].lower() == search_name.lower():
                print(f"found {s}")
                break
            else:
                print("student not found")
    # exit
    elif choice == "4":
        print("exiting program")
        break
    else:
        print("invalid choice, try again")
