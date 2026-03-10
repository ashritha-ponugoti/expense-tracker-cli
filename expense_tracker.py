import json
import os
from datetime import datetime

DATA = "my_expenses.json"
cats = ["Food", "Travel", "Fun", "Shopping", "Health", "Bills", "Other"]

def load():
    if os.path.exists(DATA):
        f = open(DATA, "r")
        data = json.load(f)
        f.close()
        return data
    return []

def save(expenses):
    f = open(DATA, "w")
    json.dump(expenses, f)
    f.close()

def add(expenses):
    print("\n-- Add Expense --")
    try:
        amt = float(input("Amount (Rs): "))
    except:
        print("enter a valid number")
        return

    print("Category:")
    for i in range(len(cats)):
        print(f" {i+1}. {cats[i]}")
    try:
        ch = int(input("choice: "))
        cat = cats[ch-1]
    except:
        cat = "Other"

    desc = input("Description: ")
    if desc == "":
        desc = cat

    now = datetime.now().strftime("%d-%m-%Y %H:%M")
    e = {
        "id": len(expenses) + 1,
        "amt": amt,
        "cat": cat,
        "desc": desc,
        "date": now
    }
    expenses.append(e)
    save(expenses)
    print(f"saved! Rs{amt} for {desc}")

def show_all(expenses):
    print("\n-- All Expenses --")
    if len(expenses) == 0:
        print("no expenses yet")
        return
    total = 0
    for e in expenses:
        print(f"[{e['id']}] {e['date']}  {e['cat']}  Rs{e['amt']}  {e['desc']}")
        total += e['amt']
    print(f"\nTotal: Rs{total}")

def summary(expenses):
    if len(expenses) == 0:
        print("no data")
        return
    catwise = {}
    total = 0
    for e in expenses:
        c = e['cat']
        if c not in catwise:
            catwise[c] = 0
        catwise[c] += e['amt']
        total += e['amt']
    print("\n-- Summary --")
    for c, amt in catwise.items():
        bar = "#" * int((amt/total) * 20)
        print(f"{c:12} Rs{amt:.0f}  {bar}")

def delete(expenses):
    show_all(expenses)
    try:
        eid = int(input("\nEnter ID to delete: "))
    except:
        print("invalid")
        return
    for i in range(len(expenses)):
        if expenses[i]['id'] == eid:
            r = expenses.pop(i)
            save(expenses)
            print(f"deleted: {r['desc']}")
            return
    print("not found")

def main():
    print("=== Expense Tracker ===")
    expenses = load()
    while True:
        print("\n1. add  2. view  3. summary  4. delete  5. exit")
        ch = input(">> ")
        if ch == "1":
            add(expenses)
        elif ch == "2":
            show_all(expenses)
        elif ch == "3":
            summary(expenses)
        elif ch == "4":
            delete(expenses)
        elif ch == "5":
            print("bye!")
            break
        else:
            print("try again")

main()
