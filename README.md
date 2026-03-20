# 📇 Simple Contact Management System

A lightweight, user-friendly command-line application for managing contacts with persistent storage.

## ✨ Features

- **🔒 Data Validation**: Validates phone numbers and email formats
- **💾 Persistent Storage**: Automatically saves contacts to JSON file
- **🔍 Search Functionality**: Find contacts by name with partial matching
- **✏️ Edit Contacts**: Update contact information easily
- **🗑️ Delete Contacts**: Remove contacts with confirmation
- **📊 Statistics**: View contact statistics and insights
- **🎨 Clean Interface**: Intuitive menu-driven CLI with emojis

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- No external dependencies required (uses only Python standard library)

### Installation & Running

1. **Clone or download the project files**
2. **Navigate to the project directory**
   ```bash
   cd path/to/Simple-Contact-Management-System
   ```
3. **Run the application**
   ```bash
   python main.py
   ```

## 📋 Usage Guide

### Main Menu Options

1. **➕ Add Contact**
   - Enter name, phone number, and email
   - Automatic validation of phone and email formats
   - Duplicate prevention

2. **👁️ View All Contacts**
   - Display all saved contacts in a clean format
   - Shows total contact count

3. **🔍 Search Contact**
   - Search contacts by name
   - Supports partial matching
   - Case-insensitive search

4. **✏️ Edit Contact**
   - Select contact to edit
   - Update any field (name, phone, email)
   - Keep current values by pressing Enter

5. **🗑️ Delete Contact**
   - Select contact to delete
   - Confirmation prompt before deletion
   - Prevents accidental deletions

6. **📊 Contact Statistics**
   - View total number of contacts
   - Email domain analysis
   - Contact insights

7. **🚪 Exit**
   - Gracefully exit the application
   - All changes are automatically saved

## 📁 File Structure

```
Simple-Contact-Management-System/
├── main.py              # Main CLI application
├── contact.py           # Contact class and ContactManager
├── contacts.json        # Data storage (auto-created)
├── requirements.txt     # Dependencies (standard library only)
└── README.md           # This file
```

## 🔧 Technical Details

### Data Validation

**Phone Number Formats Supported:**
- `(123) 456-7890`
- `123-456-7890`
- `1234567890`
- `+1234567890`

**Email Format:**
- Standard email validation using regex
- Example: `user@example.com`

### Data Storage

- **Format**: JSON file (`contacts.json`)
- **Encoding**: UTF-8 (supports Unicode characters)
- **Auto-save**: Changes are saved immediately
- **Backup**: File is created automatically on first run

### Error Handling

- Graceful handling of file operations
- Input validation with user-friendly error messages
- Recovery from corrupted data files

## 🎯 Features Implemented

### Core Features ✅
- [x] Add contacts with validation
- [x] View all contacts
- [x] Edit existing contacts
- [x] Delete contacts with confirmation
- [x] Persistent JSON storage
- [x] Search functionality
- [x] Contact statistics

### Advanced Features ✅
- [x] Input validation (phone, email)
- [x] Duplicate prevention
- [x] Error handling and recovery
- [x] Clean CLI interface with emojis
- [x] Cross-platform compatibility
- [x] Unicode support

### Future Enhancements 🔄
- [ ] Import/Export contacts (CSV, vCard)
- [ ] Contact groups/categories
- [ ] Advanced search filters
- [ ] GUI version (Tkinter/PyQt)
- [ ] Cloud synchronization
- [ ] Contact photos
- [ ] Birthday reminders

## 🐛 Troubleshooting

### Common Issues

1. **"Error loading contacts" message**
   - Check if `contacts.json` file is corrupted
   - Delete the file and restart (you'll lose existing data)

2. **"Invalid phone number format"**
   - Ensure phone number matches supported formats
   - Examples: `123-456-7890`, `(123) 456-7890`, `+1234567890`

3. **"Invalid email format"**
   - Ensure email follows standard format: `user@domain.com`

### Data Recovery

If `contacts.json` becomes corrupted:
1. The application will create a new empty file
2. Check for backup files in the same directory
3. Restore from backup if available

## 📝 Development

### Code Structure

- **`Contact` class**: Data model with validation
- **`ContactManager` class**: Business logic and storage
- **`ContactCLI` class**: User interface and interaction

### Design Principles

- **Single Responsibility**: Each class has one clear purpose
- **Data Validation**: Input validation at multiple levels
- **Error Handling**: Graceful failure and recovery
- **User Experience**: Clear feedback and intuitive interface

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 📞 Support

If you encounter any issues or have suggestions:
- Check the troubleshooting section
- Create an issue in the repository
- Provide detailed error messages and steps to reproduce

---

**Made with ❤️ for learning and practical use**
# Task-3-Prodgy
