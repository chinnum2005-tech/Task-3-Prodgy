#!/usr/bin/env python3
"""
Simple Contact Management System - CLI Interface
A command-line interface for managing contacts with persistent storage.
"""

from contact import ContactManager
import sys
import os

try:
    # Ensure emojis / Unicode output works reliably in Windows terminals.
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


class Colors:
    """ANSI color codes for terminal output."""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'
    
    @staticmethod
    def colorize(text: str, color: str) -> str:
        """Apply color to text."""
        return f"{color}{text}{Colors.END}"


class ContactCLI:
    """Command-line interface for contact management."""
    
    def __init__(self):
        self.manager = ContactManager()
    
    def clear_screen(self):
        """Clear the console screen."""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_header(self):
        """Display application header."""
        print(Colors.colorize("=" * 60, Colors.CYAN))
        print(Colors.colorize("    📇 SIMPLE CONTACT MANAGEMENT SYSTEM", Colors.BOLD + Colors.HEADER))
        print(Colors.colorize("=" * 60, Colors.CYAN))
        print()
    
    def display_menu(self):
        """Display main menu options."""
        print("📋 MAIN MENU:")
        print("1. ➕ Add Contact")
        print("2. 👁️  View All Contacts")
        print("3. 🔍 Search Contact")
        print("4. 🔎 Advanced Search")
        print("5. ✏️  Edit Contact")
        print("6. 🗑️  Delete Contact")
        print("7. 📊 Contact Statistics")
        print("8. 📂 View Categories")
        print("9. 🎂 Birthday Reminders")
        print("10. 💾 Backup Contacts")
        print("11. 📤 Export Contacts (JSON)")
        print("12. 📥 Import Contacts (JSON)")
        print("13. 🚪 Exit")
        print()
    
    def get_input(self, prompt: str) -> str:
        """Get user input with validation."""
        return input(prompt).strip()
    
    def get_validated_input(self, prompt: str, validator=None) -> str:
        """Get validated user input."""
        while True:
            value = self.get_input(prompt)
            if value and (validator is None or validator(value)):
                return value
            print("❌ Invalid input. Please try again.")
    
    def add_contact(self):
        """Add a new contact."""
        self.clear_screen()
        self.display_header()
        print("➕ ADD NEW CONTACT")
        print("-" * 30)
        
        name = self.get_input("Enter name: ")
        if not name:
            print(Colors.colorize("❌ Name cannot be empty!", Colors.RED))
            return
        
        phone = self.get_input("Enter phone number: ")
        if not phone:
            print(Colors.colorize("❌ Phone number cannot be empty!", Colors.RED))
            return
        
        email = self.get_input("Enter email address: ")
        if not email:
            print(Colors.colorize("❌ Email cannot be empty!", Colors.RED))
            return
        
        category = self.get_input("Enter category [General]: ") or "General"
        birthday = self.get_input("Enter birthday (YYYY-MM-DD) []: ")
        notes = self.get_input("Enter notes []: ")
        
        if self.manager.add_contact(name, phone, email, category, birthday, notes):
            print(Colors.colorize("✅ Contact added successfully!", Colors.GREEN))
        else:
            print(Colors.colorize("❌ Failed to add contact.", Colors.RED))
        
        input("\nPress Enter to continue...")
    
    def view_contacts(self):
        """Display all contacts."""
        self.clear_screen()
        self.display_header()
        print("👁️ ALL CONTACTS")
        print("-" * 30)
        
        contacts = self.manager.get_all_contacts()
        
        if not contacts:
            print("📭 No contacts found.")
        else:
            print(f"Total contacts: {len(contacts)}")
            print()
            for i, contact in enumerate(contacts, 1):
                print(f"📍 {i}. {contact.name}")
                print(f"   📞 {contact.phone}")
                print(f"   📧 {contact.email}")
                if contact.category != "General":
                    print(f"   📂 {contact.category}")
                if contact.birthday:
                    print(f"   🎂 {contact.birthday}")
                if contact.notes:
                    print(f"   📝 {contact.notes}")
                print("-" * 30)
        
        input("\nPress Enter to continue...")
    
    def search_contact(self):
        """Search for contacts by name."""
        self.clear_screen()
        self.display_header()
        print("🔍 SEARCH CONTACT")
        print("-" * 30)
        
        search_term = self.get_input("Enter name to search: ")
        if not search_term:
            print("❌ Search term cannot be empty!")
            return
        
        contacts = self.manager.find_contacts_by_name(search_term)
        
        if not contacts:
            print(f"📭 No contacts found matching '{search_term}'.")
        else:
            print(f"Found {len(contacts)} contact(s):")
            print()
            for i, contact in enumerate(contacts, 1):
                print(f"📍 {i}. {contact.name}")
                print(f"   📞 {contact.phone}")
                print(f"   📧 {contact.email}")
                print("-" * 30)
        
        input("\nPress Enter to continue...")
    
    def edit_contact(self):
        """Edit an existing contact."""
        self.clear_screen()
        self.display_header()
        print("✏️ EDIT CONTACT")
        print("-" * 30)
        
        contacts = self.manager.get_all_contacts()
        if not contacts:
            print("📭 No contacts available to edit.")
            input("\nPress Enter to continue...")
            return
        
        print("Available contacts:")
        for i, contact in enumerate(contacts, 1):
            print(f"{i}. {contact.name}")
        
        try:
            choice = int(self.get_input("\nEnter contact number to edit (1-{}): ".format(len(contacts))))
            if choice < 1 or choice > len(contacts):
                print("❌ Invalid selection!")
                return
            
            contact = contacts[choice - 1]
            print(f"\nCurrent details for {contact.name}:")
            print(f"📞 Phone: {contact.phone}")
            print(f"📧 Email: {contact.email}")
            print(f"📂 Category: {contact.category}")
            print(f"🎂 Birthday: {contact.birthday or 'Not set'}")
            print(f"📝 Notes: {contact.notes or 'No notes'}")
            
            print("\nEnter new details (press Enter to keep current):")
            
            new_name = self.get_input(f"Name [{contact.name}]: ")
            new_phone = self.get_input(f"Phone [{contact.phone}]: ")
            new_email = self.get_input(f"Email [{contact.email}]: ")
            new_category = self.get_input(f"Category [{contact.category}]: ")
            new_birthday = self.get_input(f"Birthday [{contact.birthday}]: ")
            new_notes = self.get_input(f"Notes [{contact.notes}]: ")
            
            # Only update if something changed
            if new_name or new_phone or new_email or new_category or new_birthday or new_notes:
                if self.manager.update_contact(choice - 1, new_name or None, new_phone or None, new_email or None, new_category or None, new_birthday or None, new_notes or None):
                    print("✅ Contact updated successfully!")
                else:
                    print("❌ Failed to update contact.")
            else:
                print("ℹ️ No changes made.")
        
        except ValueError:
            print("❌ Invalid input!")
        
        input("\nPress Enter to continue...")
    
    def delete_contact(self):
        """Delete a contact."""
        self.clear_screen()
        self.display_header()
        print("🗑️ DELETE CONTACT")
        print("-" * 30)
        
        contacts = self.manager.get_all_contacts()
        if not contacts:
            print("📭 No contacts available to delete.")
            input("\nPress Enter to continue...")
            return
        
        print("Available contacts:")
        for i, contact in enumerate(contacts, 1):
            print(f"{i}. {contact.name} ({contact.phone})")
        
        try:
            choice = int(self.get_input("\nEnter contact number to delete (1-{}): ".format(len(contacts))))
            if choice < 1 or choice > len(contacts):
                print("❌ Invalid selection!")
                return
            
            contact = contacts[choice - 1]
            confirm = self.get_input(f"Are you sure you want to delete '{contact.name}'? (y/N): ").lower()
            
            if confirm == 'y' or confirm == 'yes':
                if self.manager.delete_contact(choice - 1):
                    print("✅ Contact deleted successfully!")
                else:
                    print("❌ Failed to delete contact.")
            else:
                print("❌ Deletion cancelled.")
        
        except ValueError:
            print("❌ Invalid input!")
        
        input("\nPress Enter to continue...")
    
    def show_statistics(self):
        """Display contact statistics."""
        self.clear_screen()
        self.display_header()
        print("📊 CONTACT STATISTICS")
        print("-" * 30)
        
        total = self.manager.get_contact_count()
        print(f"📇 Total Contacts: {total}")
        
        if total > 0:
            contacts = self.manager.get_all_contacts()
            unique_domains = set()
            for contact in contacts:
                domain = contact.email.split('@')[-1] if '@' in contact.email else 'Unknown'
                unique_domains.add(domain)
            
            print(f"🌐 Unique Email Domains: {len(unique_domains)}")
            print(f"📧 Most Common Domain: {max(unique_domains, key=lambda x: sum(1 for c in contacts if x in c.email))}")
        
        input("\nPress Enter to continue...")

    def export_contacts_json(self):
        """Export contacts to a JSON file."""
        self.clear_screen()
        self.display_header()
        print("📤 EXPORT CONTACTS (JSON)")
        print("-" * 30)

        filename = self.get_input("Enter output filename [contacts_export.json]: ")
        if not filename:
            filename = "contacts_export.json"

        try:
            self.manager.export_to_json(filename)
            print(f"✅ Exported {self.manager.get_contact_count()} contacts to '{filename}'")
        except Exception as e:
            print(f"❌ Export failed: {e}")

        input("\nPress Enter to continue...")

    def import_contacts_json(self):
        """Import contacts from a JSON file."""
        self.clear_screen()
        self.display_header()
        print("📥 IMPORT CONTACTS (JSON)")
        print("-" * 30)

        filename = self.get_input("Enter input filename [contacts_export.json]: ")
        if not filename:
            filename = "contacts_export.json"

        try:
            added = self.manager.import_from_json(filename, merge=True)
            print(f"✅ Imported contacts from '{filename}'. Added: {added}")
        except FileNotFoundError:
            print("❌ File not found.")
        except Exception as e:
            print(f"❌ Import failed: {e}")

        input("\nPress Enter to continue...")
    
    def advanced_search(self):
        """Advanced search with multiple criteria."""
        self.clear_screen()
        self.display_header()
        print("🔎 ADVANCED SEARCH")
        print("-" * 30)
        
        name = self.get_input("Enter name to search (leave empty to skip): ")
        category = self.get_input("Enter category to filter (leave empty to skip): ")
        email_domain = self.get_input("Enter email domain to filter (leave empty to skip): ")
        
        contacts = self.manager.find_contacts_by_multiple_criteria(name, category, email_domain)
        
        if not contacts:
            print("📭 No contacts found matching your criteria.")
        else:
            print(f"Found {len(contacts)} contact(s):")
            print()
            for i, contact in enumerate(contacts, 1):
                print(f"📍 {i}. {contact.name}")
                print(f"   📞 {contact.phone}")
                print(f"   📧 {contact.email}")
                if contact.category != "General":
                    print(f"   📂 {contact.category}")
                if contact.birthday:
                    print(f"   🎂 {contact.birthday}")
                if contact.notes:
                    print(f"   📝 {contact.notes}")
                print("-" * 30)
        
        input("\nPress Enter to continue...")
    
    def view_categories(self):
        """View contacts by category."""
        self.clear_screen()
        self.display_header()
        print("📂 VIEW BY CATEGORY")
        print("-" * 30)
        
        categories = self.manager.get_all_categories()
        
        if not categories:
            print("📭 No categories found.")
        else:
            for category in categories:
                contacts = self.manager.get_contacts_by_category(category)
                print(f"\n📂 {category} ({len(contacts)} contacts)")
                print("=" * 40)
                for i, contact in enumerate(contacts, 1):
                    print(f"  {i}. {contact.name} - {contact.phone}")
                    if contact.email:
                        print(f"     📧 {contact.email}")
        
        input("\nPress Enter to continue...")
    
    def birthday_reminders(self):
        """Show upcoming birthdays."""
        self.clear_screen()
        self.display_header()
        print("🎂 BIRTHDAY REMINDERS")
        print("-" * 30)
        
        from datetime import datetime, timedelta
        
        today = datetime.now()
        upcoming_contacts = []
        
        for contact in self.manager.get_all_contacts():
            if contact.birthday:
                try:
                    birthday_date = datetime.strptime(contact.birthday, "%Y-%m-%d")
                    # Create birthday for current year
                    this_year_birthday = birthday_date.replace(year=today.year)
                    
                    # If birthday has passed this year, check next year
                    if this_year_birthday < today:
                        this_year_birthday = this_year_birthday.replace(year=today.year + 1)
                    
                    days_until = (this_year_birthday - today).days
                    if days_until <= 30:  # Show birthdays within 30 days
                        upcoming_contacts.append((contact, days_until))
                except ValueError:
                    continue
        
        if not upcoming_contacts:
            print("📭 No upcoming birthdays in the next 30 days.")
        else:
            upcoming_contacts.sort(key=lambda x: x[1])  # Sort by days until birthday
            print("Upcoming birthdays:")
            print()
            for contact, days in upcoming_contacts:
                if days == 0:
                    print(f"🎉 TODAY: {contact.name} ({contact.birthday})")
                elif days == 1:
                    print(f"🎂 TOMORROW: {contact.name} ({contact.birthday})")
                else:
                    print(f"🎅 In {days} days: {contact.name} ({contact.birthday})")
                print(f"   📞 {contact.phone}")
                print("-" * 30)
        
        input("\nPress Enter to continue...")
    
    def backup_contacts(self):
        """Create backup of contacts."""
        self.clear_screen()
        self.display_header()
        print("💾 BACKUP CONTACTS")
        print("-" * 30)
        
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"contacts_backup_{timestamp}.json"
        
        try:
            self.manager.export_to_json(backup_filename)
            print(f"✅ Backup created: '{backup_filename}'")
            print(f"📊 Backed up {self.manager.get_contact_count()} contacts")
        except Exception as e:
            print(f"❌ Backup failed: {e}")
        
        input("\nPress Enter to continue...")
    
    def run(self):
        """Run the main application loop."""
        while True:
            try:
                self.clear_screen()
                self.display_header()
                self.display_menu()
                
                choice = self.get_input("Enter your choice (1-13): ")
                
                if choice == '1':
                    self.add_contact()
                elif choice == '2':
                    self.view_contacts()
                elif choice == '3':
                    self.search_contact()
                elif choice == '4':
                    self.advanced_search()
                elif choice == '5':
                    self.edit_contact()
                elif choice == '6':
                    self.delete_contact()
                elif choice == '7':
                    self.show_statistics()
                elif choice == '8':
                    self.view_categories()
                elif choice == '9':
                    self.birthday_reminders()
                elif choice == '10':
                    self.backup_contacts()
                elif choice == '11':
                    self.export_contacts_json()
                elif choice == '12':
                    self.import_contacts_json()
                elif choice == '13':
                    print("\n👋 Thank you for using Simple Contact Management System!")
                    print("📁 Your contacts are saved in 'contacts.json'")
                    break
                else:
                    print("❌ Invalid choice! Please enter a valid option.")
                    input("Press Enter to continue...")
            
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ An error occurred: {e}")
                input("Press Enter to continue...")


if __name__ == "__main__":
    cli = ContactCLI()
    cli.run()
