import os 
import json
from datetime import date


def main():
    expenses = load_expenses()
    while True:
        choice = input("Enter the activity you want to perform (Add/view/summary/delete/close)").lower()
        if choice == "add":
            add_expenses(expenses)
        elif choice == "view":
            read_expenses(expenses)
        elif choice == "summary":
            show_total(expenses)
        elif choice == "delete":
            delete_expenses(expenses)
        elif choice == "close":
            print("closing")
            break
        else:
            print("invalid input!")



def load_expenses():
    if os.path.exists("expenses.json"):
        with open("expenses.json" , "r") as f:
            return json.load(f) 
    return []
    
def save_expenses(expenses):
    with open("expenses.json" , "w") as f:
        json.dump(expenses , f , indent=2)

def add_expenses(expenses):
    description = input("What did you spend on:")
    category = input("Category:")

    while True:
        try :
            amount = int(input("Enter the amount:"))
            break
        except ValueError:
            print("The amount is invalid")

    expenses.append({
    "description" : description,
    "category" : category,
    "amount" : amount
    })
    save_expenses(expenses)
    print("The expenses has been added!")


def read_expenses(expenses):
    if expenses == []:
        print("No expenses yet!")
        return
    for number , expense in enumerate(expenses , start=1):
        print(f"{number}. {expense["description"]} ({expense["category"]}) : {expense["amount"]}")

def show_total(expenses):
    if expenses == []:
        print("No expenses yet!")
        return
    totals = {}
    for expense in expenses:
        category  = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]
    print("Expenses in each category:")
    for category,total in totals.items():
        print(f"{category} : {total}")

    grand_total = sum(totals.values())
    print(f"Total spent : {grand_total}")

def delete_expenses(expenses):
    read_expenses(expenses)
    if expenses == []:
        return
    try:
        number = int(input("Enter the index of the expense you want to delete:"))
        if number < 1 or number > len(expenses):
            print("Number is invalid!")
            return
        removed = expenses.pop(number - 1)
        save_expenses(expenses)
        print("The expense has been deleted!")

    except (ValueError,IndexError):
        print("Number is invalid!")

main()