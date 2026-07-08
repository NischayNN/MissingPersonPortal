import csv
import os

FILE_NAME = "persons.csv"


# Create CSV file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Age", "Gender", "City", "Last Seen", "Status"])


def add_person():

    person_id = input("Enter ID: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    gender = input("Enter Gender: ")
    city = input("Enter City: ")
    last_seen = input("Enter Last Seen Location: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            person_id,
            name,
            age,
            gender,
            city,
            last_seen,
            "Missing"
        ])

    print("\nPerson Added Successfully!\n")


def view_all():

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        print("\n========== MISSING PERSONS ==========\n")

        for row in reader:
            print(row)


def search_person():

    search = input("Enter Name: ").lower()

    found = False

    with open(FILE_NAME, "r") as file:

        reader = csv.reader(file)

        for row in reader:

            if len(row) > 1 and row[1].lower() == search:
                print(row)
                found = True

    if not found:
        print("\nPerson Not Found")


def mark_found():

    person_id = input("Enter Person ID: ")

    rows = []

    found = False

    with open(FILE_NAME, "r") as file:

        reader = csv.reader(file)

        for row in reader:

            if len(row) > 0 and row[0] == person_id:

                row[6] = "Found"

                found = True

            rows.append(row)

    with open(FILE_NAME, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerows(rows)

    if found:
        print("\nStatus Updated Successfully!")

    else:
        print("\nPerson Not Found")


def delete_person():

    person_id = input("Enter Person ID: ")

    rows = []

    found = False

    with open(FILE_NAME, "r") as file:

        reader = csv.reader(file)

        for row in reader:

            if len(row) > 0 and row[0] == person_id:

                found = True
                continue

            rows.append(row)

    with open(FILE_NAME, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerows(rows)

    if found:
        print("\nRecord Deleted Successfully!")

    else:
        print("\nPerson Not Found")


while True:

    print("\n===============================")
    print(" MISSING PERSON PORTAL")
    print("===============================")

    print("1. Add Missing Person")
    print("2. View All")
    print("3. Search Person")
    print("4. Mark As Found")
    print("5. Delete Record")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_person()

    elif choice == "2":
        view_all()

    elif choice == "3":
        search_person()

    elif choice == "4":
        mark_found()

    elif choice == "5":
        delete_person()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")