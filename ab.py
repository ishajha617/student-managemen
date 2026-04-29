# # # food delivery system 

# # # menu = {
# # #     "pizza": 250,
# # #     "burger": 120,
# # #     "pasta": 180,
# # #     "sandwich": 100,
# # #     "cold drink": 50
# # # }

# #menu 
# while True:
#  print("\nmenu:")
#  print("1. pizza - rs250")
#  print("2. burger - rs120")
#  print("3. pasta - rs180")
#  print("4. sandwich - rs100")
#  print("5. cold drink - rs50")

# total = 0 

# choice = int(input("\nEnter item number(1-5): "))
# if  choice == 1:
#     qty = int(input("enter quantity:- "))
#     total = 250 * qty
# elif choice == 2:
#     qty = int(input("enter quantity:- "))
#     total = 120 * qty
# elif choice == 3:
#     qty = int(input("enter quantity:- "))
#     total = 180 * qty
# elif choice == 4:
#     qty = int(input("enter quantity:- "))
#     total = 100 * qty
# elif choice == 5:
#     qty = int(input("enter quantity:- "))
#     total = 50 * qty
# else:
#     print("invalid choice")

# # nested if for  discount 

# if total > 0 :
#     print("\ntotal bill:", total)
#     if total > 500:
#         print("you are eligible for discount")
#         member = input("are you a member ? (yes/no): ")
#         if member == "yes":
#             discount = total * 0.2
#             total = total - discount
#             print("20% discount applied")
#         else:
#             discount = total * 0.1
#             total = total - discount
#             print("10% discount applied")
#     else:
#         print("no discount")
#     #delivery charge 
#     distance = float(input("\nEnter delivery distance in km:- "))
#     if distance <= 3:
#         delivery = 0
#     elif distance <= 7:
#         delivery = 30
#     else:
#         delivery = 60
#     print("delivery charges:-", delivery)

#     #final bill
#     total = total + delivery
#     print("\nfinal amount to pay:- ", total)
#     print("order placed successfully")
# else:
#     print("no order placed")



# #######################################################################################################

# print("welcome to hotel booking ")

# print("\nRoom Types:- ")
# print("1. standard - rs1000")
# print("2. deluxe - rs 2000")
# print("3. suite - rs3000")

# choice = int(input("\nEnter room type (1-3):- "))
# days = int(input("enter number of days:- "))

# total = 0


# if choice == 1:
#     total = 1000 * days
# elif choice == 2:
#     total = 2000 * days
# elif choice == 3:
#     total = 3000 * days
# else:
#     print("invalid choice")

# if total > 0:
#     print("room cost:- ", total)

#     if total > 5000:
#         member = input("are you a member? (yes/no):- ")

#         if member == "yes":
#             discount = total * 0.2
#             total = total - discount
#             print("20% discount applied")
#         else:
#             discount = total * 0.1
#             total -= discount
#             print("10% discount applied")
#     print("final amount to pay:- ", total)
#     print("booking successful")




# while True:
#     print("\nmenu")
#     print("1. pizza - 200")
#     print("2. burger - 120")
#     print("3. exit")


#     choice = int(input("enter your option:- "))
#     if choice == 1:
#         qty  = int(input("enter quantity:- "))
#         total = qty * 200

#         if total > 500:
#             total *= 0.9
#         print("total bill:- ", total)

#     elif choice == 2:
#         qty = int(input("enter quantity:- "))
#         total = qty * 120

#         if total > 300:
#             total *= 0.85
#         print("total bill:- ", total)
#     elif choice == 3:
#         break
#     else:
#      print("invalid option")

user = "admin"
password = "1234"

attempts = 0

while attempts < 3:
    username = input("enter username:- ")
    passw = input("enter passowrd:- ")

    if username == user and password == passw:
        print("login successful")
        break
    else:
        print("wrong information")
        attempts += 1

    if attempts == 3:
        print("account locked")