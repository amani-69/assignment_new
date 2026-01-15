'42' + '1'  
42 + 1       
type('42')   
type(42)    


float("3.14")
type(float("3.14"))


type(True)



7 / 2
7 // 2


10 % 3

"Hello" * 3


number = 7

if number % 2 == 0:
    print("Even")
else:
    print("Odd")


#exits the loop at once

#continues executing after the loop

for i in range(1, 11):
    if i == 5 or i == 6:
        continue
    print(i)


numbers = [1, 2, 3]
numbers.append(4)

#mutability

#Use square brackets [] or the .get() method.
student = {"name": "Amani", "age": 20}

student["name"]

def add(a, b):
    return a + b


#None


#Parameter	Variable listed in the function definition
#Argument	Actual value passed to the function

def grade_calculator():
    name = input("Enter student's name: ")

    scores = []
    for i in range(5):
        score = float(input(f"Enter score {i + 1}: "))
        scores.append(score)

    average = sum(scores) / len(scores)

    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"

    print("\n--- Grade Summary ---")
    print(f"Student Name: {name}")
    print(f"Average Score: {average:.2f}")
    print(f"Letter Grade: {grade}")

# Call the function to run the program
grade_calculator()




contacts = {}

def add_contact():
    name = input("Please enter contact name: ")
    phone = input("Please enter phone number: ")
    contacts[name] = phone
    print("Contact has been added successfully.")
    
def view_contacts():
    if not contacts:
        print("contact not found or does not exist.")
    else:
        for name, phone in contacts.items():
            print(f"{name}; {phone}")


def search_contact():
    name = input("Enter name to search: ")
    if name in contacts:
        print(f"{name}; {contacts[name]}")
    else:
        print("Contact not found or does not exist.")


def delete_contact():
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        print("Contact deleted.")
    else:
        print("Contact not found or dos not exist.")


def menu():
    print("\n--- CONTACT BOOK ---")
    print("1. Add contact")
    print("2. View all contacts")
    print("3. Search for a contact")
    print("4. Delete a contact")
    print("5. Quit")

while True:
    menu()
    choice = input("Choose an option (1-5): ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Goodbye!")
        break
    else:

        print("Invalid choice. Please Try again.")