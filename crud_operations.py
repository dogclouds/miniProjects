#1 Student Grade Management System
d = {}

while True:
    try:
        a = int(input(""" 
#1. Add Student
#2. Update Grade
#3. Get Grade
#4. Display All
#5. Exit

enter here :
"""))

        if a == 1:
            b = input("enter student name : ")
            c = input("enter student grade : ")
            d[b] = c
            print(d)

        elif a == 2:
            b = input("enter student name : ")
            print(d[b])

        elif a == 3:
            print(d)

        elif a == 5:
            break

    except ValueError:
        print("plz enter an integer")

print(d)


#2 Expense Tracker
d = {}

def add_expense():
    c = input("Enter category (Food, Transport, etc.): ")
    amt = int(input("Enter amount: "))

    # store expenses as a list per category
    if c not in d:
        d[c] = []
    d[c].append(amt)

    print("Expense added.")

def show_expense():
    c = input("Enter category (Food, Transport, etc.): ")
    print(d.get(c, "No expenses found."))

def save_expense():
    with open("expenses.txt", "w") as f:
        for category, amounts in d.items():
            for amt in amounts:
                f.write(f"{category}: {amt}\n")
    print("Expenses saved. Exiting...")

while True:
    try:
        print("""
1. Add Expense
2. View Expenses by Category
3. Save & Exit
""")
        a = int(input("Enter choice: "))

        if a == 1:
            add_expense()
        elif a == 2:
            show_expense()
        elif a == 3:
            save_expense()
            break

    except ValueError as e:
        pass
 
#3 Contact Book


a = {}

def add_contact():
    c = input("Enter name: ")
    e = int(input("Enter phone: "))
    a[c] = [e]

def search_contact():
    search = input('Enter name to search: ')
    value = list(filter(lambda name: search in name, a.keys()))
    print(value)

def display_contact():
    print(a)

def save_contacts():
    with open("contacts.txt", "w") as file:
        for name, phone in a.items():
            file.write(f"{name}: {phone}\n")
    print("Contacts saved.")


while True:
    try:
        print(""" 
#1. Add Contact
#2. Search Contact
#3. Display Contacts
#4. Save & Exit
""")
        b = int(input("Enter choice: "))
        if b == 1:
            add_contact()
        elif b == 2:
            search_contact()
        elif b == 3:
            display_contact()
        elif b == 4:
            save_contacts()
            break
        else:
            print("Invalid choice.")
    except ValueError as aa:
        print("Error:", aa)


#♣4 Temperature Converter


def Fahrenheit() : 
    f = float(input("Enter temperature in Fahrenheit: "))
    c = (f - 32) * 5 / 9
    print("Temperature in Celsius:", c)
def celsius() :
    c = float(input("Enter temperature in Celsius: "))
    f = (c * 9 / 5) + 32
    print("Temperature in Fahrenheit:", f)
a = str(input('f or c')) 
if a == 'f' :
    Fahrenheit()
elif a == "c" :
    celsius()


#5 Number Guessing Game

import random
att = 0
c = random.randint(1, 100)
print(c)

while True :
    att +=1
    a = int(input('Guess a number (1-100):'))
    if a > c :
        print('too high guess again')
    elif a < c : 
        print('too low try again')
    elif a == c :
        print(f"you guessed right in {att} attempts")
        break


#6 TO DO APP

toDoList = []
userChoice = 0

def add_task():
    task = input("Enter a task: ")
    toDoList.append(task)
    print("Task added.")

def view_tasks():
    if len(toDoList) < 1:
        print('No Tasks available')
    else:
        for i, task in enumerate(toDoList, start=1):
            print(f"{i}. {task}")

def delete_task():
    if len(toDoList) == 0:
        print('no tasks to delete')
    else:
        taskDelete = int(input('which task number to delete.'))
        if taskDelete < 1 or taskDelete > len(toDoList):
            print('task number out of range')
        else:
            dlt = toDoList.pop(taskDelete - 1)
            print(f"{dlt} is deleted")

def quit_app():
    print('"Exiting the To-Do App. Goodbye!"')

while userChoice != 4:
    userChoice = int(input("""--- To-Do Menu ---
    1. Add a task
    2. View tasks
    3. Delete a task
    4. Quit : """))

    if userChoice == 1:
        add_task()

    elif userChoice == 2:
        view_tasks()

    elif userChoice == 3:
        delete_task()

    elif userChoice == 4:
        quit_app()
        break


#7 Banking System
userAccount = {"User": 0.0}   # ← initialize balance

def deposit() : 
    a = float(input('how much money you want to depost : '))
    userAccount["User"] += a

def withdraw() :
    a = float(input("how much money u want to withdraw : "))
    userAccount["User"] -= a

def check() :
    print(userAccount["User"])

while True :
    print(""" #1. Deposit
    #2. Withdraw
    #3. Check Balance
    #4. Exit
    """)
    choice = int(input("enter choice : "))
    if choice == 1 : 
        deposit()
    elif choice == 2 :
        withdraw()
    elif choice == 3 :
        check()
    elif choice == 4 :
        break

#8  Unit Converter
def km_to_miles(km):
    return km * 0.621371

def kg_to_lbs(kg):
    return kg * 2.20462

print("1. KM to Miles")
print("2. KG to Lbs")

choice = input("Enter choice: ")

if choice == "1":
    km = float(input("Enter value in KM: "))
    print(f"Miles: {km_to_miles(km):.2f}")

elif choice == "2":
    kg = float(input("Enter value in KG: "))
    print(f"Lbs: {kg_to_lbs(kg):.2f}")

else:
    print("Invalid choice.")
