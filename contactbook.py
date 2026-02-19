contacts = []


def add_contacts():
    print("\n --- ADD NEW CONTACT ---")
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    print("\u2705 Contact added successfully!\n")


def view_contacts():
    print("\n--- Contact List ---")
    if not contacts:
        print("No contacts found.\n")
        return
    
    for index, contact in enumerate(contacts, start=1):
        print(f"{index}. {contact['name']} - {contact['phone']}")
    print()

def search_contact():
    print("\n--- Search Contact ---")
    search_term = input("Enter name or phone number: ").lower()


    found = False
    for contact in contacts:
        if search_term in contact["name"].lower() or search_term in contact["phone"]:
            print("\nContact Found:")
            print(f"Name: {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            print(f"Address: {contact['address']}\n")
            found = True

    if not found:
        print("\u274C Contact not found.\n")

def update_contact():
    print("\n--- Update Contact ---")     
    name = input("Enter the name of the contact to update: ").lower()


    for contact in contacts:
        if contact["name"].lower() == name:
            print("Leave blank to keep current value.")  


            new_phone = input(f"New Phone ({contact['phone']}): ")
            new_email = input(f"New Email ({contact['email']}): ")
            new_address = input(f"New Address ({contact['address']}): ")


            if new_phone:
                contact["phone"] = new_phone
            if new_email:
                contact["email"] = new_email
            if new_address:
                contact["address"] = new_address


            print("\u2705 Contact updated successfully!\n")
            return
        
        print("\u274C Contact not found.\n")


def delete_contact():
    print("\n--- Delete Contact ---")
    name = input("Enter the name of the contact to delete: ").lower()


    for contact in contacts:
        if contact["name"].lower() == name:
            contacts.remove(contact)
            print("\U0001F5D1 Contact deleted successfully!\n")
            return
            
    print("\u274C Contact not found.\n")

def main():
    while True:
        print("======= Contact Book =======")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")


        choice = input("Choose an option (1-6): ")

        if choice == "1":
            add_contacts()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("\U0001F44B Exiting Contact Book. Goodbye!")
            break
        else: 
            print("\u274C Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()