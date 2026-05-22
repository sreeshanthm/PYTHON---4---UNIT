def create_note():
    note = input("Write your note: ")
    with open("notes.txt", "a") as f:
        f.write(note + "\n")
    print(" Note saved!")

def read_notes():
    print("\n Your Notes:\n")

    try:
        with open("notes.txt", "r") as f:
            data = f.read()
            print(data)
    except:
        print("No notes found!")

while True:
    print("\n1.Create Note  2.Read Notes  3.Exit")
    ch = input("Enter choice: ")

    if ch == "1":
        create_note()
    elif ch == "2":
        read_notes()
    elif ch == "3":
        break
    else:
        print("Invalid choice!")