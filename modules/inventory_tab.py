from PyQt5.QtWidgets import *
from database import connect
import sqlite3

class InventoryTab(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        # ======================
        # CLASS SECTION (CRUD)
        # ======================
        class_group = QGroupBox("Manage Classes")
        class_layout = QHBoxLayout()

        self.class_input = QLineEdit()
        self.class_input.setPlaceholderText("Enter Class Name")

        add_class_btn = QPushButton("Add Class")
        add_class_btn.clicked.connect(self.add_class)

        edit_class_btn = QPushButton("Edit Class Name")
        edit_class_btn.clicked.connect(self.edit_class)

        delete_class_btn = QPushButton("Delete Class")
        delete_class_btn.clicked.connect(self.delete_class)

        class_layout.addWidget(self.class_input)
        class_layout.addWidget(add_class_btn)
        class_layout.addWidget(edit_class_btn)
        class_layout.addWidget(delete_class_btn)
        class_group.setLayout(class_layout)
        layout.addWidget(class_group)

        # Combo to select class for edit/delete
        self.class_combo = QComboBox()
        layout.addWidget(QLabel("Select Class for Edit/Delete:"))
        layout.addWidget(self.class_combo)

        # ======================
        # STUDENT SECTION
        # ======================
        student_group = QGroupBox("Add New Student")
        student_layout = QFormLayout()

        self.name_input = QLineEdit()
        self.father_input = QLineEdit()
        self.leaves_input = QSpinBox()
        self.presents_input = QSpinBox()
        self.contact_input = QLineEdit()
        self.address_input = QLineEdit()
        self.fee_input = QSpinBox()
        self.fee_input.setRange(0, 100000)
        self.class_combo_student = QComboBox()

        student_layout.addRow("Name:", self.name_input)
        student_layout.addRow("Father Name:", self.father_input)
        student_layout.addRow("Leaves:", self.leaves_input)
        student_layout.addRow("Presents:", self.presents_input)
        student_layout.addRow("Contact:", self.contact_input)
        student_layout.addRow("Address:", self.address_input)
        student_layout.addRow("Monthly Fee:", self.fee_input)
        student_layout.addRow("Class:", self.class_combo_student)

        add_student_btn = QPushButton("Add Student")
        add_student_btn.clicked.connect(self.add_student)
        student_layout.addRow(add_student_btn)
        student_group.setLayout(student_layout)
        layout.addWidget(student_group)

        # ======================
        # TEACHER SECTION
        # ======================
        teacher_group = QGroupBox("Add New Teacher")
        teacher_layout = QFormLayout()

        self.t_name = QLineEdit()
        self.t_father = QLineEdit()
        self.t_leaves = QSpinBox()
        self.t_presents = QSpinBox()
        self.t_contact = QLineEdit()
        self.t_salary = QSpinBox()
        self.t_salary.setRange(0, 100000)
        self.class_combo_teacher = QComboBox()

        teacher_layout.addRow("Name:", self.t_name)
        teacher_layout.addRow("Father Name:", self.t_father)
        teacher_layout.addRow("Leaves:", self.t_leaves)
        teacher_layout.addRow("Presents:", self.t_presents)
        teacher_layout.addRow("Contact:", self.t_contact)
        teacher_layout.addRow("Monthly Salary:", self.t_salary)
        teacher_layout.addRow("Class:", self.class_combo_teacher)

        add_teacher_btn = QPushButton("Add Teacher")
        add_teacher_btn.clicked.connect(self.add_teacher)
        teacher_layout.addRow(add_teacher_btn)
        teacher_group.setLayout(teacher_layout)
        layout.addWidget(teacher_group)

        self.setLayout(layout)

        # Load class lists in all combos
        self.load_classes()

    # ==========================
    # Load Classes
    # ==========================
    def load_classes(self):
        self.class_combo.clear()
        self.class_combo_student.clear()
        self.class_combo_teacher.clear()

        conn = connect()
        cursor = conn.cursor()
        cursor.execute("SELECT id, class_name FROM classes ORDER BY id")
        classes = cursor.fetchall()
        conn.close()

        self.classes = classes  # save for reference in edit/delete

        for cls in classes:
            display_text = f"{cls[0]} - {cls[1]}"
            self.class_combo.addItem(display_text)
            self.class_combo_student.addItem(display_text)
            self.class_combo_teacher.addItem(display_text)

    # ==========================
    # Add Class
    # ==========================
    def add_class(self):
        name = self.class_input.text().strip()
        if not name:
            QMessageBox.warning(self, "Error", "Class name required")
            return
        conn = connect()
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO classes (class_name) VALUES (?)", (name,))
            conn.commit()
            QMessageBox.information(self, "Success", "Class Added")
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Error", "Class already exists")
        conn.close()
        self.class_input.clear()
        self.load_classes()

    # ==========================
    # Edit Class
    # ==========================
    def edit_class(self):
        selected = self.class_combo.currentText()
        if not selected:
            QMessageBox.warning(self, "Error", "Select a class to edit")
            return

        new_name = self.class_input.text().strip()
        if not new_name:
            QMessageBox.warning(self, "Error", "Enter new class name")
            return

        class_id = selected.split(" - ")[0]
        conn = connect()
        cursor = conn.cursor()
        try:
            cursor.execute("UPDATE classes SET class_name=? WHERE id=?", (new_name, class_id))
            conn.commit()
            QMessageBox.information(self, "Success", "Class Updated")
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Error", "Class name already exists")
        conn.close()
        self.class_input.clear()
        self.load_classes()

    # ==========================
    # Delete Class
    # ==========================
    def delete_class(self):
        selected = self.class_combo.currentText()
        if not selected:
            QMessageBox.warning(self, "Error", "Select a class to delete")
            return

        class_id = selected.split(" - ")[0]

        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this class? All students and teacher in this class will also be deleted!",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            conn = connect()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM classes WHERE id=?", (class_id,))
            conn.commit()
            conn.close()
            QMessageBox.information(self, "Deleted", "Class Deleted")
            self.load_classes()

    # ==========================
    # Add Student
    # ==========================
    def add_student(self):
        name = self.name_input.text().strip()
        father = self.father_input.text().strip()
        leaves = self.leaves_input.value()
        presents = self.presents_input.value()
        contact = self.contact_input.text().strip()
        address = self.address_input.text().strip()
        fee = self.fee_input.value()

        selected = self.class_combo_student.currentText()
        if not selected:
            QMessageBox.warning(self, "Error", "Select Class")
            return

        class_id = selected.split(" - ")[0]

        if not name:
            QMessageBox.warning(self, "Error", "Student name required")
            return

        conn = connect()
        cursor = conn.cursor()

        # 🔥 Generate Roll Number (IMPORTANT)
        cursor.execute("SELECT MAX(roll_no) FROM students WHERE class_id=?", (class_id,))
        max_roll = cursor.fetchone()[0]
        if max_roll is None:
            max_roll = 0
        roll_no = max_roll + 1

        cursor.execute("""
        INSERT INTO students
        (roll_no, name, father_name, leaves, presents,
        contact, address, monthly_fee, class_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            roll_no, name, father, leaves, presents,
            contact, address, fee, class_id
        ))

        conn.commit()
        conn.close()

        QMessageBox.information(self, "Success", f"Student Added with Roll No: {roll_no}")

        # Clear fields
        self.name_input.clear()
        self.father_input.clear()
        self.leaves_input.setValue(0)
        self.presents_input.setValue(0)
        self.contact_input.clear()
        self.address_input.clear()
        self.fee_input.setValue(0)
        # Clear fields
        self.name_input.clear()
        self.father_input.clear()
        self.leaves_input.setValue(0)
        self.presents_input.setValue(0)
        self.contact_input.clear()
        self.address_input.clear()
        self.fee_input.setValue(0)

    # ==========================
    # Add Teacher
    # ==========================
    def add_teacher(self):
        name = self.t_name.text().strip()
        father = self.t_father.text().strip()
        leaves = self.t_leaves.value()
        presents = self.t_presents.value()
        contact = self.t_contact.text().strip()
        salary = self.t_salary.value()

        selected = self.class_combo_teacher.currentText()
        if not selected:
            QMessageBox.warning(self, "Error", "Select Class for Teacher")
            return

        class_id = selected.split(" - ")[0]

        if not name:
            QMessageBox.warning(self, "Error", "Teacher name required")
            return

        conn = connect()
        cursor = conn.cursor()
        try:
            cursor.execute("""
            INSERT INTO teachers
            (name, father_name, leaves, presents, contact, monthly_salary, class_id)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (name, father, leaves, presents, contact, salary, class_id))
            conn.commit()
            QMessageBox.information(self, "Success", "Teacher Added Successfully")
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Error", "Each class can have only one teacher")
        conn.close()

        # Clear fields
        self.t_name.clear()
        self.t_father.clear()
        self.t_leaves.setValue(0)
        self.t_presents.setValue(0)
        self.t_contact.clear()
        self.t_salary.setValue(0)