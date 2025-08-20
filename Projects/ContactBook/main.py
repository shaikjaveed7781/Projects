import os

# Node class for Linked List
class ContactNode:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email
        self.next = None


class ContactList:
    def __init__(self):
        self.head = None

    # Insert contact in alphabetical order
    def insert_contact(self, name, phone, email):
        new_node = ContactNode(name, phone, email)
        if self.head is None or name.lower() < self.head.name.lower():
            new_node.next = self.head
            self.head = new_node
        else:
            current = self.head
            while current.next and current.next.name.lower() < name.lower():
                current = current.next
            new_node.next = current.next
            current.next = new_node
        print(f"Contact '{name}' added successfully!")

    # Search contact by name
    def search_contact(self, name):
        current = self.head
        while current:
            if current.name.lower() == name.lower():
                print(f"Found: {current.name} | {current.phone} | {current.email}")
                return current
            current = current.next
        print("Contact not found!")
        return None

    # Update contact
    def update_contact(self, name, new_phone, new_email):
        contact = self.search_contact(name)
        if contact:
            contact.phone = new_phone
            contact.email = new_email
            print(f"Contact '{name}' updated!")

    # Delete contact
    def delete_contact(self, name):
        current = self.head
        prev = None
        while current:
            if current.name.lower() == name.lower():
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                print(f"Contact '{name}' deleted!")
                return
            prev = current
            current = current.next
        print("Contact not found!")

    # Display all contacts
    def display_contacts(self):
        if not self.head:
            print("No contacts available.")
            return
        print("\nContact List:")
        current = self.head
        while current:
            print(f"{current.name} | {current.phone} | {current.email}")
            current = current.next

    # Save contacts to file
    def save_to_file(self, filename="contacts.txt"):
        with open(filename, "w") as f:
            current = self.head
            while current:
                f.write(f"{current.name},{current.phone},{current.email}\n")
                current = current.next
        print("Contacts saved to file!")

    # Load contacts from file
    def load_from_file(self, filename="contacts.txt"):
        if not os.path.exists(filename):
            return
        with open(filename, "r") as f:
            for line in f:
                name, phone, email = line.strip().split(",")
                self.insert_contact(name, phone, email)
        print("Contacts loaded from file!")


# --------- MAIN PROGRAM ----------
def main():
    contact_list = ContactList()
    contact_list.load_from_file()

    while True:
        print("\n------ CONTACT MANAGEMENT ------")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. Display All Contacts")
        print("6. Save & Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter Name: ")
            phone = input("Enter Phone: ")
            email = input("Enter Email: ")
            contact_list.insert_contact(name, phone, email)

        elif choice == "2":
            name = input("Enter Name to Search: ")
            contact_list.search_contact(name)

        elif choice == "3":
            name = input("Enter Name to Update: ")
            phone = input("Enter New Phone: ")
            email = input("Enter New Email: ")
            contact_list.update_contact(name, phone, email)

        elif choice == "4":
            name = input("Enter Name to Delete: ")
            contact_list.delete_contact(name)

        elif choice == "5":
            contact_list.display_contacts()

        elif choice == "6":
            contact_list.save_to_file()
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
