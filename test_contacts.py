#!/usr/bin/env python3
"""
Test script for Simple Contact Management System
Tests all major functionality to ensure everything works correctly.
"""

import os
import json
from contact import Contact, ContactManager


def test_contact_validation():
    """Test Contact class validation."""
    print("[TEST] Testing Contact Validation...")
    
    # Valid contacts
    try:
        contact1 = Contact("John Doe", "123-456-7890", "john@example.com")
        contact2 = Contact("Jane Smith", "(555) 123-4567", "jane.smith@company.org")
        contact3 = Contact("Bob Wilson", "+1-800-555-0199", "bob.wilson@domain.co.uk")
        print("[OK] Valid contacts created successfully")
    except Exception as e:
        print(f"[FAIL] Failed to create valid contacts: {e}")
        return False
    
    # Invalid contacts
    invalid_cases = [
        ("", "123-456-7890", "test@example.com"),  # Empty name
        ("John", "123", "test@example.com"),  # Invalid phone
        ("John", "123-456-7890", "invalid-email"),  # Invalid email
    ]
    
    for name, phone, email in invalid_cases:
        try:
            Contact(name, phone, email)
            print(f"[FAIL] Should have failed for: {name}, {phone}, {email}")
            return False
        except ValueError:
            pass  # Expected
    
    print("[OK] Contact validation tests passed")
    return True


def test_contact_manager():
    """Test ContactManager functionality."""
    print("\n[TEST] Testing ContactManager...")
    
    # Use test file
    test_file = "test_contacts.json"
    
    # Clean up any existing test file
    if os.path.exists(test_file):
        os.remove(test_file)
    
    manager = ContactManager(test_file)
    
    # Test adding contacts
    print("[TEST] Testing add contact...")
    if not manager.add_contact("Alice Johnson", "555-123-4567", "alice@test.com"):
        print("[FAIL] Failed to add contact")
        return False
    
    if not manager.add_contact("Bob Brown", "444-987-6543", "bob@test.org"):
        print("[FAIL] Failed to add contact")
        return False
    
    # Test duplicate prevention
    if manager.add_contact("Alice Johnson", "555-123-4567", "alice@test.com"):
        print("[FAIL] Should have prevented duplicate")
        return False
    
    print("[OK] Add contact tests passed")
    
    # Test getting contacts
    print("[TEST] Testing get contacts...")
    contacts = manager.get_all_contacts()
    if len(contacts) != 2:
        print(f"[FAIL] Expected 2 contacts, got {len(contacts)}")
        return False
    
    print("[OK] Get contacts tests passed")
    
    # Test search
    print("[TEST] Testing search...")
    alice_contacts = manager.find_contacts_by_name("Alice")
    if len(alice_contacts) != 1:
        print(f"[FAIL] Expected 1 Alice contact, got {len(alice_contacts)}")
        return False
    
    partial_contacts = manager.find_contacts_by_name("Jo")
    if len(partial_contacts) != 1:
        print(f"[FAIL] Expected 1 contact with 'Jo', got {len(partial_contacts)}")
        return False
    
    print("[OK] Search tests passed")
    
    # Test update
    print("[TEST] Testing update...")
    if not manager.update_contact(0, "Alice Updated", "555-123-4567", "alice.updated@test.com"):
        print("[FAIL] Failed to update contact")
        return False
    
    updated_contact = manager.find_contact_by_index(0)
    if updated_contact.name != "Alice Updated":
        print(f"[FAIL] Expected 'Alice Updated', got '{updated_contact.name}'")
        return False
    
    print("[OK] Update tests passed")
    
    # Test delete
    print("[TEST] Testing delete...")
    if not manager.delete_contact(1):
        print("[FAIL] Failed to delete contact")
        return False
    
    if len(manager.get_all_contacts()) != 1:
        print(f"[FAIL] Expected 1 contact after deletion, got {len(manager.get_all_contacts())}")
        return False
    
    print("[OK] Delete tests passed")
    
    # Test persistence
    print("[TEST] Testing persistence...")
    manager2 = ContactManager(test_file)
    contacts = manager2.get_all_contacts()
    if len(contacts) != 1 or contacts[0].name != "Alice Updated":
        print(f"[FAIL] Persistence failed. Expected 1 Alice Updated, got {len(contacts)} contacts")
        return False
    
    print("[OK] Persistence tests passed")
    
    # Clean up
    os.remove(test_file)
    
    print("[OK] ContactManager tests passed")
    return True


def test_file_operations():
    """Test file operations edge cases."""
    print("\n[TEST] Testing File Operations...")
    
    test_file = "test_edge_cases.json"
    
    # Clean up
    if os.path.exists(test_file):
        os.remove(test_file)
    
    # Test with empty file
    with open(test_file, 'w') as f:
        f.write("")  # Empty file
    
    manager = ContactManager(test_file)
    if len(manager.get_all_contacts()) != 0:
        print("[FAIL] Should handle empty file")
        return False
    
    # Test with invalid JSON
    with open(test_file, 'w') as f:
        f.write("{ invalid json }")
    
    manager = ContactManager(test_file)
    if len(manager.get_all_contacts()) != 0:
        print("[FAIL] Should handle invalid JSON")
        return False
    
    # Clean up
    os.remove(test_file)
    
    print("[OK] File operations tests passed")
    return True


def test_statistics():
    """Test statistics functionality."""
    print("\n[TEST] Testing Statistics...")
    
    test_file = "test_stats.json"
    
    # Clean up
    if os.path.exists(test_file):
        os.remove(test_file)
    
    manager = ContactManager(test_file)
    
    # Add test contacts
    manager.add_contact("User1", "123-456-7890", "user1@gmail.com")
    manager.add_contact("User2", "234-567-8901", "user2@yahoo.com")
    manager.add_contact("User3", "345-678-9012", "user3@gmail.com")
    
    count = manager.get_contact_count()
    if count != 3:
        print(f"[FAIL] Expected 3 contacts, got {count}")
        return False
    
    # Clean up
    os.remove(test_file)
    
    print("[OK] Statistics tests passed")
    return True


def run_all_tests():
    """Run all tests."""
    print("Starting Simple Contact Management System Tests")
    print("=" * 60)
    
    tests = [
        test_contact_validation,
        test_contact_manager,
        test_file_operations,
        test_statistics,
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
            else:
                print(f"[FAIL] {test.__name__} failed")
        except Exception as e:
            print(f"[FAIL] {test.__name__} failed with exception: {e}")
    
    print("\n" + "=" * 60)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("All tests passed! The system is working correctly.")
        return True
    else:
        print("Some tests failed. Please check the implementation.")
        return False


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
