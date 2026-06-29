import json
import os

if os.path.exists('expenses.json'):
    with open("expenses.json", "r", encoding="utf-8") as f:
        expenses = json.load(f)
else:
    expenses = []

months = [
    (1, "styczeń", "styczniu"),
    (2, "luty", "lutym"),
    (3, "marzec", "marcu"),
    (4, "kwiecień", "kwietniu"),
    (5, "maj", "maju"),
    (6, "czerwiec", "czerwcu"),
    (7, "lipiec", "lipcu"),
    (8, "sierpień", "sierpniu"),
    (9, "wrzesień", "wrześniu"),
    (10, "październik", "październiku"),
    (11, "listopad", "listopadzie"),
    (12, "grudzień", "grudniu")
]

selected_month = ()

def show_expenses(month):
    print('----------------------')
    print("Wydatki w " + month[2])
    for expense in expenses:
        if expense[3] == month[0]:
            print(f'{expense[0]} - {expense[1]} PLN ({expense[2]})')


def add_expense(month):
    print('--------------')
    print("Nowy wydatek w " + month[2])
    expense_title = input("Podaj nazwę wydatku: ")
    expense_amount = int(input("Podaj kwotę (PLN): "))
    expense_type = input("Podaj rodzaj wydatku (jedzenie, rozrywka, dom, inne): ")

    expense = (expense_title, expense_amount, expense_type, month[0])
    expenses.append(expense)

while True:
    print()
    month_input = int(input("Wybierz miesiąc (1-12): "))

    if month_input == 0:
        with open("expenses.json", "w", encoding="utf-8") as f:
            json.dump(expenses, f, ensure_ascii=False)
        break

    for month in months:
        if month[0] == month_input:
            selected_month = month

    if month_input < 0 or month_input > 12:
        print()
        print("Wybierz miesiąc wskazując liczbę od 1 (styczeń) do 1 (grudzień) lub 0, jeżeli chcesz opóścić program")


    while True:
        print()
        print("Wybrany miesiąc: " + selected_month[1])
        print("""0. Powrót do wyboru miesiąca.
        1. Wyświetl wszystkie wydatki.
        2. Dodaj wydatki.""")
        choice = int(input("Wybierz opcję: "))

        if choice == 0:
            break

        if choice == 1:
            show_expenses(selected_month)

        if choice == 2:
            add_expense(selected_month)

        if choice < 0 or choice > 2:
            print()
            print("Wybierz opcję poprzez cyfry 0, 1, 2")
            continue