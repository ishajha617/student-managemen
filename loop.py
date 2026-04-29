# balance = 10000

# while True:
#     print("\n1. chcek balance")
#     print("2. withdraw")
#     print("3. deposit")
#     print("4. exit")

#     choice = int(input("enter choice number:- "))

#     if choice == 1:
#         print("balance:- ", balance)

#     elif choice == 2:
#         amount = int(input("enter withdraw amount:- "))
#         if amount <= balance:
#             balance -= amount
#             print("updated balance:- ", balance)
#         else:
#             print("insufficient balance")
#     elif choice == 3:
#         amount = int(input("enter deposit amount:- "))
#         balance += amount
#         print("updated balance:- ", balance)
    
#     elif choice == 4:
#         print("thank you for using our services")
#         break
#     else:
#         print("invalid choice")


# def greet(name):
#     print("hello", name)

# greet("isha")

# def add(a, b):
#     return a + b

# result = add(5, 3)
# print(result)


# def greet(name="guest"):
#     print("hello", name)

# greet()
# greet("isha")

# def student(name, age):
#     print(name, age)

# student(age=20, name="isha")

def student_result(marks_dict):
    total = sum(marks_dict.values())
    percentage = total / len(marks_dict)

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 75:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    else:
        grade = "Fail"

    print("\n--- Report Card ---")
    for subject, marks in marks_dict.items():
        print(subject, ":", marks)

    print("Total:", total)
    print("Percentage:", percentage)
    print("Grade:", grade)


# Example
marks = { "Math": 95, "English": 85, "Science": 88, "Computer": 92}

student_result(marks)

# def calculate_mraks(marks):
#     total = sum(marks)
#     percentage = total / len(marks)

#     if percentage >= 90:
#         grade = "a+"
#     elif percentage >= 75:
#         grade = "a"
#     elif percentage >= 60:
#         grade = "b"
#     elif percentage >= 50:
#         grade = "c"
#     else:
#         grade = "fail"
#     return total, percentage, grade

# student_marks = [95, 85, 88, 92]
# total_marks, percentage_of_marks, grade_of_our_student = calculate_mraks(student_marks)

# print("isha total marks:- ", total_marks)
# print("percentage:- ", percentage_of_marks)
# print("grade:- ", grade_of_our_student)