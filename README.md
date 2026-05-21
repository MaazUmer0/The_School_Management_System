🕌 Madarsa Management System

A complete desktop-based Madarsa Management System built using Python and PyQt5 for managing students, teachers, attendance, fees, salaries, classes, invoices, and records.

Designed specially for Madaris and Islamic educational institutes in Pakistan.

---

✨ Features

📚 Student Management
- Add Students
- Edit Student Details
- Delete Students
- Auto Roll Number Generation
- Attendance Management
- Monthly Fee Management

---

👨‍🏫 Teacher Management
- Add Teachers
- Assign One Teacher Per Class
- Teacher Attendance
- Salary Management
- Edit/Delete Teachers

---

🏫 Class Management
- Add Classes
- Edit Class Names
- Delete Classes
- Auto Update Across System

---

💰 Finance System
- Student Fee Submission
- Teacher Salary Submission
- PDF Invoice Generation
- Urdu Voucher Printing
- Student & Office Copy
- Organized Invoice Folders

---

🔍 Smart Search System
Search by:
- Student ID
- Teacher ID
- Student Name
- Teacher Name

Includes:
- Attendance Updates
- Instant Record Lookup

---

---

🛠 Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Core Programming |
| PyQt5 | GUI/Desktop Interface |
| SQLite3 | Local Database |
| FPDF | PDF Invoice Generation |
| PyInstaller | EXE Build |
| OOP | Project Architecture |

---


⚙ Installation

#1️⃣ Clone Repository

```bash
git clone 

---

2️⃣ Open Project Folder

```bash
cd madarsa-management-system
```

---

3️⃣ Install Requirements

```bash
pip install -r requirements.txt
```

---

▶ Running the Project

```bash
python main.py
```

---

📦 Build EXE File

Install PyInstaller:

```bash
pip install pyinstaller
```

Build EXE:

```bash
pyinstaller --onefile --windowed --icon=icon.ico --add-data "sms.jpg;." main.py
```

EXE will be created inside:

```bash
dist/
```

---

🗄 Database System

The system uses SQLite database.

Database file:

```bash
database.db
```

##Important
Keep database outside EXE to preserve client data during software updates.

---

🧾 PDF Invoice System

The software automatically generates:
- Student Fee Vouchers
- Teacher Salary Vouchers

Generated PDFs are saved inside:

```bash
invoices/
```

---

🧠 Architecture Overview

The project follows modular architecture:

| Module | Responsibility |
|--------|----------------|
| ClassesTab | Student & Class View |
| TeachersTab | Teacher Management |
| FinanceTab | Fees, Salaries & PDFs |
| InventoryTab | CRUD Operations |
| SearchTab | Search & Attendance |
| database.py | Database Connection |
| pdf_generator.py | Resource Path Utilities |

---

🔥 Important Development Notes

#Resource Path System

The project uses:

```python
resource_path()
```

to correctly load files in:
- Development Mode
- EXE Mode (PyInstaller)

This prevents missing image/path issues after converting to EXE.

---

🚨 Common Issues

PDF Not Generating

Possible Reasons
- Missing `sms.jpg`
- Wrong image path
- Method indentation issue
- Missing FPDF installation

Install FPDF:

```bash
pip install fpdf
```

---

UNIQUE Constraint Error

If teacher update crashes:

```bash
sqlite3.IntegrityError: UNIQUE constraint failed: teachers.class_id
```

Reason:
- One class can only have one teacher assigned.

---

📌 Future Improvements

- Backup System
- Multi-User Login
- Cloud Sync
- Student Result Management
- WhatsApp Notifications
- Fee Reports
- Analytics Dashboard

---

👨‍💻 Developer

Developed by Maaz using Python & PyQt5.

Focused on creating affordable management software for Madaris and educational institutes.

---

📜 License

This project is open-source and available for educational purposes.
