import re
import json
import os
import csv
import tempfile
from typing import Dict, List, Optional, Sequence, Tuple
from dataclasses import dataclass, asdict


@dataclass
class Contact:
    """Represents a contact with validation."""
    name: str
    phone: str
    email: str
    category: str = "General"
    birthday: str = ""
    notes: str = ""
    
    def __post_init__(self):
        """Validate contact data after initialization."""
        if not self.name or not self.name.strip():
            raise ValueError("Name cannot be empty")
        
        self.phone = self._normalize_phone(self.phone)
        if not self._validate_phone(self.phone):
            raise ValueError("Invalid phone number format")
        
        if not self._validate_email(self.email):
            raise ValueError("Invalid email format")
    
    @staticmethod
    def _validate_phone(phone: str) -> bool:
        """Validate phone number format."""
        # Accept formats: (123) 456-7890, 123-456-7890, 1234567890, +1234567890
        # We validate the normalized phone, so allow only digits and a single leading '+'.
        pattern = r'^\+?\d{10,15}$'
        return bool(re.match(pattern, phone.strip()))

    @staticmethod
    def _normalize_phone(phone: str) -> str:
        """
        Normalize phone numbers for consistent comparisons and storage.

        - Keeps a leading '+' (if present)
        - Removes spaces, dashes, dots, parentheses
        """
        phone = phone.strip()
        has_plus = phone.startswith("+")
        digits = re.sub(r"[^0-9]", "", phone)
        if has_plus and digits:
            return "+" + digits
        return digits
    
    @staticmethod
    def _validate_email(email: str) -> bool:
        """Validate email format."""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email.strip()))
    
    def to_dict(self) -> Dict:
        """Convert contact to dictionary."""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Contact':
        """Create contact from dictionary."""
        return cls(**data)


class ContactManager:
    """Manages contact operations with persistent storage."""
    
    def __init__(self, storage_file: str = "contacts.json"):
        self.storage_file = storage_file
        self.contacts: List[Contact] = []
        self.load_contacts()
    
    def load_contacts(self) -> None:
        """Load contacts from JSON file."""
        try:
            if os.path.exists(self.storage_file):
                with open(self.storage_file, 'r', encoding='utf-8') as file:
                    data = json.load(file)
                    self.contacts = [Contact.from_dict(contact_data) for contact_data in data]
            else:
                self.contacts = []
        except (json.JSONDecodeError, FileNotFoundError, ValueError) as e:
            print(f"Error loading contacts: {e}")
            self.contacts = []
    
    def save_contacts(self) -> None:
        """Save contacts to JSON file."""
        tmp_path = None
        try:
            os.makedirs(os.path.dirname(self.storage_file) or ".", exist_ok=True)
            fd, tmp_path = tempfile.mkstemp(prefix="contacts_", suffix=".json", dir=".")
            with os.fdopen(fd, "w", encoding="utf-8") as file:
                data = [contact.to_dict() for contact in self.contacts]
                json.dump(data, file, indent=2, ensure_ascii=False)
            os.replace(tmp_path, self.storage_file)
        except Exception as e:
            print(f"Error saving contacts: {e}")
        finally:
            if tmp_path and os.path.exists(tmp_path):
                try:
                    os.remove(tmp_path)
                except OSError:
                    pass
    
    def add_contact(self, name: str, phone: str, email: str, category: str = "General", birthday: str = "", notes: str = "") -> bool:
        """Add a new contact."""
        try:
            new_contact = Contact(name.strip(), phone.strip(), email.strip(), category.strip(), birthday.strip(), notes.strip())
            
            # Check for duplicate (same name and phone)
            for contact in self.contacts:
                if contact.name.lower() == new_contact.name.lower() and contact.phone == new_contact.phone:
                    print("Contact with this name and phone already exists!")
                    return False
            
            self.contacts.append(new_contact)
            self.save_contacts()
            return True
        except ValueError as e:
            print(f"Error adding contact: {e}")
            return False
    
    def get_all_contacts(self) -> List[Contact]:
        """Get all contacts."""
        return self.contacts.copy()
    
    def get_contacts_by_category(self, category: str) -> List[Contact]:
        """Get contacts by category."""
        return [contact for contact in self.contacts if contact.category.lower() == category.lower()]
    
    def get_all_categories(self) -> List[str]:
        """Get all unique categories."""
        return sorted(list(set(contact.category for contact in self.contacts)))
    
    def find_contact_by_index(self, index: int) -> Optional[Contact]:
        """Find contact by index."""
        if 0 <= index < len(self.contacts):
            return self.contacts[index]
        return None
    
    def find_contacts_by_name(self, name: str) -> List[Contact]:
        """Find contacts by name (partial match)."""
        name_lower = name.lower()
        return [contact for contact in self.contacts if name_lower in contact.name.lower()]
    
    def find_contacts_by_multiple_criteria(self, name: str = "", category: str = "", email_domain: str = "") -> List[Contact]:
        """Find contacts by multiple criteria."""
        results = self.contacts.copy()
        
        if name:
            name_lower = name.lower()
            results = [c for c in results if name_lower in c.name.lower()]
        
        if category:
            category_lower = category.lower()
            results = [c for c in results if category_lower in c.category.lower()]
        
        if email_domain:
            domain_lower = email_domain.lower()
            results = [c for c in results if domain_lower in c.email.lower()]
        
        return results
    
    def update_contact(self, index: int, name: str = None, phone: str = None, email: str = None, category: str = None, birthday: str = None, notes: str = None) -> bool:
        """Update contact at given index."""
        try:
            if index < 0 or index >= len(self.contacts):
                print("Invalid contact index!")
                return False
            
            contact = self.contacts[index]
            
            # Create updated contact with validation
            updated_name = name.strip() if name else contact.name
            updated_phone = phone.strip() if phone else contact.phone
            updated_email = email.strip() if email else contact.email
            updated_category = category.strip() if category else contact.category
            updated_birthday = birthday.strip() if birthday else contact.birthday
            updated_notes = notes.strip() if notes else contact.notes
            
            updated_contact = Contact(updated_name, updated_phone, updated_email, updated_category, updated_birthday, updated_notes)
            
            # Check for duplicates (excluding current contact)
            for i, other_contact in enumerate(self.contacts):
                if i != index and other_contact.name.lower() == updated_contact.name.lower() and other_contact.phone == updated_contact.phone:
                    print("Another contact with this name and phone already exists!")
                    return False
            
            self.contacts[index] = updated_contact
            self.save_contacts()
            return True
        except ValueError as e:
            print(f"Error updating contact: {e}")
            return False
    
    def delete_contact(self, index: int) -> bool:
        """Delete contact at given index."""
        if 0 <= index < len(self.contacts):
            deleted_contact = self.contacts.pop(index)
            self.save_contacts()
            return True
        return False
    
    def get_contact_count(self) -> int:
        """Get total number of contacts."""
        return len(self.contacts)

    def export_to_json(self, filename: str) -> None:
        """Export current contacts to a JSON file."""
        data = [contact.to_dict() for contact in self.contacts]
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def import_from_json(self, filename: str, merge: bool = True) -> int:
        """
        Import contacts from a JSON file.

        If merge=True, it will add non-duplicates and keep existing contacts.
        If merge=False, it will replace current contacts with imported ones.

        Returns:
            Number of contacts added (merge=True) or loaded (merge=False).
        """
        with open(filename, "r", encoding="utf-8") as f:
            raw = json.load(f)
        imported = [Contact.from_dict(c) for c in raw]

        if not merge:
            self.contacts = imported
            self.save_contacts()
            return len(imported)

        added = 0
        for c in imported:
            if any(existing.name.lower() == c.name.lower() and existing.phone == c.phone for existing in self.contacts):
                continue
            self.contacts.append(c)
            added += 1
        self.save_contacts()
        return added

    def export_to_csv(self, filename: str) -> None:
        """Export current contacts to CSV (name,phone,email)."""
        with open(filename, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["name", "phone", "email"])
            writer.writeheader()
            for contact in self.contacts:
                writer.writerow(contact.to_dict())

    def import_from_csv(self, filename: str, merge: bool = True) -> int:
        """
        Import contacts from CSV (name,phone,email).

        Returns:
            Number of contacts added (merge=True) or loaded (merge=False).
        """
        with open(filename, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            imported: List[Contact] = []
            for row in reader:
                imported.append(Contact(row["name"], row["phone"], row["email"]))

        if not merge:
            self.contacts = imported
            self.save_contacts()
            return len(imported)

        added = 0
        for c in imported:
            if any(existing.name.lower() == c.name.lower() and existing.phone == c.phone for existing in self.contacts):
                continue
            self.contacts.append(c)
            added += 1
        self.save_contacts()
        return added
