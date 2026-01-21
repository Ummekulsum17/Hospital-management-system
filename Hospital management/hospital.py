
patients = [
    {"id": 1, "name": "Riya", "age": 25, "disease": "Fever"},
    {"id": 2, "name": "Rashmi", "age": 24, "disease": "Malaria"},
    {"id": 3, "name": "Amit", "age": 30, "disease": "Diabetes"},
    {"id": 4, "name": "Sneha", "age": 28, "disease": "Cold"},
    {"id": 5, "name": "Rahul", "age": 35, "disease": "Hypertension"},
    {"id": 6, "name": "Anita", "age": 32, "disease": "Asthma"},
    {"id": 7, "name": "Vikram", "age": 40, "disease": "Arthritis"},
    {"id": 8, "name": "Neha", "age": 22, "disease": "Allergy"},
    {"id": 9, "name": "Suresh", "age": 45, "disease": "Fever"},
    {"id": 10, "name": "Priya", "age": 27, "disease": "Migraine"}
]


def add_patient():
    pid = int(input("Enter patient id: "))
    name = input("Enter patient name: ")
    age = int(input("Enter patient age: "))
    disease = input("Enter patient disease: ")
    patient = {"id": pid, "name": name, "age": age, "disease": disease}
    patients.append(patient)
    print("Patient added successfully!")

def view_patients():
    if not patients:
        print("No patient records found.")
        return
    for p in patients:
        print(f"ID: {p['id']}, Name: {p['name']}, Age: {p['age']}, Disease: {p['disease']}")

def search_patient():
    pid = int(input("Enter Patient ID to search: "))
    for p in patients:
        if p["id"] == pid:
            print(f"ID: {p['id']}, Name: {p['name']}, Age: {p['age']}, Disease: {p['disease']}")
            return
    print("Patient not found.")

def update_patient():
    pid = int(input("Enter Patient ID to update: "))
    for p in patients:
        if p["id"] == pid:
            p["name"] = input("Enter new name: ")
            p["age"] = int(input("Enter new age: "))
            p["disease"] = input("Enter new disease: ")
            print("Patient updated successfully!")
            return
    print("Patient not found.")

def delete_patient():
    pid = int(input("Enter Patient ID to delete: "))
    for p in patients:
        if p["id"] == pid:
            patients.remove(p)
            print("Patient deleted successfully!")
            return
    print("Patient not found.")

while True:
    print("Hospital Management System")
    print("1. Add Patient")
    print("2. View Patients")
    print("3. Search Patient")
    print("4. Update Patient")
    print("5. Delete Patient")
    print("6. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        add_patient()
    elif choice == "2":
        view_patients()
    elif choice == "3":
        search_patient()
    elif choice == "4":
        update_patient()
    elif choice == "5":
        delete_patient()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Try again.")
