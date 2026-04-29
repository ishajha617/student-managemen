import csv 
import os 


file_name = "expenses.csv"

#file create agre exist nhi karta 
def initialize_file():
    if not os.path.exists(file_name):
        with open(file_name, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["amount", "category"])
        print("file created successfully")

#expense add karne (csv me save)
def add_expense():
    amount = input("enter expense amount:- ")
    category = input("enter category:- ")

    with open(file_name, mode="a", newline='') as file:
        writer = csv.writer(file)
        writer.writerow([amount, category])
    print("expense add successfully!\n")

#expenses read karna
def view_expenses():
    try:
        with open(file_name, mode="r") as file:
            reader = csv.reader(file)
            next(reader)   #skip header

            total = 0
            print("\n----expenses----")

            for row in reader:
                amount = float(row[0])
                category = row[1]

                print(f"{category}: rs{amount}")
                total += amount

            print(f"\ntotal expenses: rs{total}\n")

    except FileNotFoundError:
        print("file not found")
#main menu 
def main():
    initialize_file()

    while True:
        print("======expense tracker======")
        print("1. add expense")
        print("2. view expeneses")
        print("3. exit")

        choice = input("enter choice number:- ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            print("exiting ")
            break
        else:
            print("invalid choice\n")
main()