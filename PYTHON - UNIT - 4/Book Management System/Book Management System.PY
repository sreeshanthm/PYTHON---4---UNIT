import csv
import json

def add_book():
    name1 = input("Enter book 1 name: ")
    author1 = input("Enter author 1: ")

    name2 = input("Enter book 2 name: ")
    author2 = input("Enter author 2: ")

    # CSV
    with open("books.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name1, author1])
        writer.writerow([name2, author2])

    # JSON
    try:
        with open("books.json", "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append({"name": name1, "author": author1})
    data.append({"name": name2, "author": author2})

    with open("books.json", "w") as f:
        json.dump(data, f)

    print("2 Books saved in CSV and JSON")


def view_books():
    print("\nBooks List:")

    try:
        with open("books.json", "r") as f:
            data = json.load(f)

        for b in data:
            print(b["name"], "-", b["author"])
    except:
        print("No data found")


while True:
    print("\n1.Add  2.View  3.Exit")
    ch = input("Choice: ")

    if ch == "1":
        add_book()
    elif ch == "2":
        view_books()
    elif ch == "3":
        break
    else:
        print("Invalid")