from PyQt5.QtWidgets import *
from database import connect

class ClassesTab(QWidget):
    def __init__(self):
        super().__init__()

        self.main_layout = QHBoxLayout()

        # ==========================
        # LEFT SIDE → Class List
        # ==========================
        self.class_list = QListWidget()
        self.class_list.clicked.connect(self.load_students)
        self.main_layout.addWidget(self.class_list, 1)

        # ==========================
        # RIGHT SIDE → Students Table
        # ==========================
        right_layout = QVBoxLayout()

        self.student_table = QTableWidget()
        self.student_table.setColumnCount(9)
        self.student_table.setHorizontalHeaderLabels([
            "ID", "Roll No", "Name", "Father", "Leaves",
            "Presents", "Contact", "Address", "Fee"
        ])
        right_layout.addWidget(self.student_table)

        # Buttons
        add_btn = QPushButton("Add Student")
        add_btn.clicked.connect(self.add_student)
        right_layout.addWidget(add_btn)

        update_btn = QPushButton("Update Attendance")
        update_btn.clicked.connect(self.update_attendance)
        right_layout.addWidget(update_btn)

        edit_btn = QPushButton("Edit Selected Student")
        edit_btn.clicked.connect(self.edit_student)
        right_layout.addWidget(edit_btn)

        delete_btn = QPushButton("Delete Selected Student")
        delete_btn.clicked.connect(self.delete_student)
        right_layout.addWidget(delete_btn)

        self.main_layout.addLayout(right_layout, 3)
        self.setLayout(self.main_layout)

        self.load_classes()

    # ==========================
    # Load Classes
    # ==========================
    def load_classes(self):
        self.class_list.clear()
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("SELECT id, class_name FROM classes")
        for row in cursor.fetchall():
            self.class_list.addItem(f"{row[0]} - {row[1]}")
        conn.close()

    # ==========================
    # Load Students of Selected Class
    # ==========================
    def load_students(self):
        selected = self.class_list.currentItem()
        if not selected:
            return

        class_id = selected.text().split(" - ")[0]

        conn = connect()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, roll_no, name, father_name, leaves,
                   presents, contact, address, monthly_fee
            FROM students WHERE class_id=?
            ORDER BY roll_no
        """, (class_id,))
        data = cursor.fetchall()
        conn.close()

        self.student_table.setRowCount(len(data))

        for row_index, row_data in enumerate(data):
            for col_index, col_data in enumerate(row_data):
                self.student_table.setItem(
                    row_index,
                    col_index,
                    QTableWidgetItem(str(col_data))
                )

    # ==========================
    # Add Student
    # ==========================
    def add_student(self):
        selected = self.class_list.currentItem()
        if not selected:
            QMessageBox.warning(self, "Error", "Select a class first")
            return
        class_id = selected.text().split(" - ")[0]

        name, ok1 = QInputDialog.getText(self, "Student Name", "Enter Name:")
        if not ok1 or not name:
            return

        father_name, ok2 = QInputDialog.getText(self, "Father Name", "Enter Father Name:")
        if not ok2:
            return

        contact, ok3 = QInputDialog.getText(self, "Contact", "Enter Contact:")
        if not ok3:
            return

        address, ok4 = QInputDialog.getText(self, "Address", "Enter Address:")
        if not ok4:
            return

        monthly_fee, ok5 = QInputDialog.getDouble(self, "Monthly Fee", "Enter Monthly Fee:")
        if not ok5:
            return

        conn = connect()
        cursor = conn.cursor()
        # Get next roll number for this class
        cursor.execute("SELECT MAX(roll_no) FROM students WHERE class_id=?", (class_id,))
        max_roll = cursor.fetchone()[0]
        if max_roll is None:
            max_roll = 0
        roll_no = max_roll + 1

        # Insert student
        cursor.execute("""
            INSERT INTO students
            (roll_no, name, father_name, class_id, leaves, presents, contact, address, monthly_fee)
            VALUES (?, ?, ?, ?, 0, 0, ?, ?, ?)
        """, (roll_no, name, father_name, class_id, contact, address, monthly_fee))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Success", f"Student Added with Roll No: {roll_no}")
        self.load_students()

    # ==========================
    # Update Attendance
    # ==========================
    def update_attendance(self):
        row = self.student_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Error", "Select student first")
            return

        student_id = self.student_table.item(row, 0).text()

        new_leaves, ok1 = QInputDialog.getInt(self, "Leaves", "Enter Leaves:")
        if not ok1:
            return

        new_presents, ok2 = QInputDialog.getInt(self, "Presents", "Enter Presents:")
        if not ok2:
            return

        conn = connect()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE students
            SET leaves=?, presents=?
            WHERE id=?
        """, (new_leaves, new_presents, student_id))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Success", "Attendance Updated")
        self.load_students()

    # ==========================
    # Edit Student
    # ==========================
    def edit_student(self):
        row = self.student_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Error", "Select student first")
            return

        student_id = self.student_table.item(row, 0).text()

        new_name, ok1 = QInputDialog.getText(self, "Edit Name", "Enter Name:")
        if not ok1:
            return

        new_father, ok2 = QInputDialog.getText(self, "Edit Father Name", "Enter Father Name:")
        if not ok2:
            return

        new_contact, ok3 = QInputDialog.getText(self, "Edit Contact", "Enter Contact:")
        if not ok3:
            return

        new_address, ok4 = QInputDialog.getText(self, "Edit Address", "Enter Address:")
        if not ok4:
            return

        new_fee, ok5 = QInputDialog.getDouble(self, "Edit Monthly Fee", "Enter Monthly Fee:")
        if not ok5:
            return

        conn = connect()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE students
            SET name=?, father_name=?, contact=?, address=?, monthly_fee=?
            WHERE id=?
        """, (new_name, new_father, new_contact, new_address, new_fee, student_id))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Success", "Student Updated Successfully")
        self.load_students()

    # ==========================
    # Delete Student
    # ==========================
    def delete_student(self):
        row = self.student_table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Error", "Select student first")
            return

        student_id = self.student_table.item(row, 0).text()

        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this student?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            conn = connect()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
            conn.commit()
            conn.close()

            QMessageBox.information(self, "Deleted", "Student Deleted Successfully")
            self.load_students()