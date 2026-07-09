import os
from models import ContactBook, PersonalContact, BusinessContact


class ContactBookCLI:
    """Handles all menus and user interaction"""

    def __init__(self):
        self.book = ContactBook()
        self.running = True

    def clear(self):
        os.system("cls" if os.name == "nt" else "clear")

    def header(self, title):
        print("\n" + "=" * 45)
        print(f"  {title}")
        print("=" * 45 + "\n")

    def run(self):
        self.clear()
        print("""
╔═══════════════════════════════════════════╗
║        CONTACT BOOK MANAGER v1.0         ║
║     Python OOP + JSON Persistence        ║
╚═══════════════════════════════════════════╝
        """)
        while self.running:
            self.main_menu()

    def main_menu(self):
        self.header("MAIN MENU")
        print(f"  Total Contacts: {self.book.count()}\n")
        print("  1. View All Contacts")
        print("  2. Add New Contact")
        print("  3. Search Contact")
        print("  4. Edit Contact")
        print("  5. Delete Contact")
        print("  6. Exit")

        choice = input("\nChoose (1-6): ").strip()

        actions = {
            "1": self.view_all,
            "2": self.add_menu,
            "3": self.search_menu,
            "4": self.edit_menu,
            "5": self.delete_menu,
            "6": self.exit_app
        }

        action = actions.get(choice)
        if action:
            action()
        else:
            print("❌ Invalid choice.")
            input("Press Enter...")

    def view_all(self):
        self.clear()
        self.header("ALL CONTACTS")
        contacts = self.book.all_contacts()
        if not contacts:
            print("  No contacts yet. Add one!\n")
        else:
            for i, c in enumerate(contacts, 1):
                print(f"{i}. {c.display()}")
        input("Press Enter to go back...")

    def add_menu(self):
        self.clear()
        self.header("ADD NEW CONTACT")

        print("  1. Personal Contact")
        print("  2. Business Contact")
        ctype = input("\nType (1-2): ").strip()

        if ctype not in ["1", "2"]:
            print("❌ Invalid.")
            input("Press Enter...")
            return

        name = input("Name: ").strip()
        if not name:
            print("❌ Name can't be empty.")
            input("Press Enter...")
            return

        phone = input("Phone: ").strip()
        email = input("Email: ").strip()

        if ctype == "1":
            contact = PersonalContact(name, phone, email)
            rel = input("Relationship (optional): ").strip()
            bday = input("Birthday YYYY-MM-DD (optional): ").strip()
            if rel:
                contact.relationship = rel
            if bday:
                contact.birthday = bday
        else:
            contact = BusinessContact(name, phone, email)
            comp = input("Company (optional): ").strip()
            job = input("Job Title (optional): ").strip()
            if comp:
                contact.company = comp
            if job:
                contact.job_title = job

        if self.book.add(contact):
            print(f"\n✅ '{name}' added and saved!")
        else:
            print(f"\n❌ '{name}' already exists.")
        input("Press Enter...")

    def search_menu(self):
        self.clear()
        self.header("SEARCH CONTACTS")
        query = input("Search by name or email: ").strip()
        if not query:
            print("❌ Empty search.")
            input("Press Enter...")
            return
        results = self.book.search(query)
        if not results:
            print(f"  No results for '{query}'.")
        else:
            print(f"  Found {len(results)} contact(s):\n")
            for c in results:
                print(c.display())
        input("Press Enter...")

    def edit_menu(self):
        self.clear()
        self.header("EDIT CONTACT")
        name = input("Enter name to edit: ").strip()
        contact = self.book.get(name)

        if not contact:
            print(f"❌ '{name}' not found.")
            input("Press Enter...")
            return

        print(f"\nCurrent:\n{contact.display()}")
        print("Edit: 1.Name  2.Phone  3.Email", end="")

        if isinstance(contact, PersonalContact):
            print("  4.Relationship  5.Birthday")
        else:
            print("  4.Company  5.Job Title")

        ch = input("\nChoose field: ").strip()

        if ch == "1":
            new_name = input("New name: ").strip()
            if new_name and new_name != name:
                self.book.delete(name)
                contact.name = new_name
                self.book.add(contact)
                print("✅ Name updated!")
        elif ch == "2":
            contact.phone = input("New phone: ").strip()
            self.book.save()
            print("✅ Phone updated!")
        elif ch == "3":
            contact.email = input("New email: ").strip()
            self.book.save()
            print("✅ Email updated!")
        elif ch == "4":
            if isinstance(contact, PersonalContact):
                contact.relationship = input("New relationship: ").strip()
            else:
                contact.company = input("New company: ").strip()
            self.book.save()
            print("✅ Updated!")
        elif ch == "5":
            if isinstance(contact, PersonalContact):
                contact.birthday = input("New birthday: ").strip()
            else:
                contact.job_title = input("New job title: ").strip()
            self.book.save()
            print("✅ Updated!")
        else:
            print("❌ Invalid.")

        input("Press Enter...")

    def delete_menu(self):
        self.clear()
        self.header("DELETE CONTACT")
        name = input("Enter name to delete: ").strip()
        contact = self.book.get(name)

        if not contact:
            print(f"❌ '{name}' not found.")
        else:
            print(f"\n{contact.display()}")
            confirm = input("Delete? (yes/no): ").strip().lower()
            if confirm == "yes":
                self.book.delete(name)
                print(f"✅ '{name}' deleted!")
            else:
                print("❌ Cancelled.")
        input("Press Enter...")

    def exit_app(self):
        print("\n✅ Goodbye! Contacts saved.\n")
        self.running = False