from PyQt5.QtWidgets import *
from database import connect
from datetime import datetime

class TeachersTab(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        # ==========================
        # Teacher Table
        # ==========================
        self.table = QTableWidget()
        self.table.setColumnCount(9)
        self.table.setHorizontalHeaderLabels([
            "ID", "Name", "Father Name", "Class", "Leaves",
            "Presents", "Contact", "Address", "Monthly Salary"
        ])
        layout.addWidget(self.table)

        # ==========================
        # Buttons
        # ==========================
        add_btn = QPushButton("Add Teacher")
        add_btn.clicked.connect(self.add_teacher)
        layout.addWidget(add_btn)

        update_btn = QPushButton("Update Attendance")
        update_btn.clicked.connect(self.update_attendance)
        layout.addWidget(update_btn)

        edit_btn = QPushButton("Edit Selected Teacher")
        edit_btn.clicked.connect(self.edit_teacher)
        layout.addWidget(edit_btn)

        delete_btn = QPushButton("Delete Selected Teacher")
        delete_btn.clicked.connect(self.delete_teacher)
        layout.addWidget(delete_btn)

        self.setLayout(layout)
        self.load_teachers()

    # ==========================
    # Load Teachers
    # ==========================
    def load_teachers(self):
        self.table.setRowCount(0)
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT t.id, t.name, t.father_name, c.class_name, t.leaves,
                   t.presents, t.contact, t.address, t.monthly_salary
            FROM teachers t
            LEFT JOIN classes c ON t.class_id = c.id
        """)
        data = cursor.fetchall()
        conn.close()

        self.table.setRowCount(len(data))
        for row_idx, row_data in enumerate(data):
            for col_idx, col_data in enumerate(row_data):
                self.table.setItem(row_idx, col_idx, QTableWidgetItem(str(col_data)))

    # ==========================
    # ==========================
    # Add Teacher
    # ==========================
    def add_teacher(self):
        name, ok1 = QInputDialog.getText(self, "Teacher Name", "Enter Teacher Name:")
        if not ok1 or not name:
            return

        father_name, ok2 = QInputDialog.getText(self, "Father Name", "Enter Father Name:")
        if not ok2 or not father_name:
            return

        # Select Class
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("SELECT id, class_name FROM classes")
        classes = cursor.fetchall()
        if not classes:
            conn.close()
            QMessageBox.warning(self, "Error", "No classes found! Add classes first.")
            return

        class_names = [f"{c[0]} - {c[1]}" for c in classes]
        class_selection, ok3 = QInputDialog.getItem(self, "Select Class", "Class:", class_names, 0, False)
        if not ok3:
            conn.close()
            return
        class_id = int(class_selection.split(" - ")[0])

        # ===== Check if class already has a teacher =====
        cursor.execute("SELECT id FROM teachers WHERE class_id=?", (class_id,))
        existing_teacher = cursor.fetchone()
        if existing_teacher:
            conn.close()
            QMessageBox.warning(self, "Error", "This class already has a teacher assigned!")
            return

        contact, ok4 = QInputDialog.getText(self, "Contact", "Enter Contact:")
        if not ok4:
            contact = ""

        address, ok5 = QInputDialog.getText(self, "Address", "Enter Address:")
        if not ok5:
            address = ""

        salary, ok6 = QInputDialog.getDouble(self, "Monthly Salary", "Enter Monthly Salary:")
        if not ok6:
            conn.close()
            return

        # Insert Teacher
        cursor.execute("""
            INSERT INTO teachers
            (name, father_name, class_id, leaves, presents, contact, address, monthly_salary)
            VALUES (?, ?, ?, 0, 0, ?, ?, ?)
        """, (name, father_name, class_id, contact, address, salary))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Success", "Teacher Added Successfully")
        self.load_teachers()
    # ==========================
    # Update Attendance
    # ==========================
    def update_attendance(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Error", "Select teacher first")
            return

        teacher_id = self.table.item(row, 0).text()

        new_leaves, ok1 = QInputDialog.getInt(self, "Leaves", "Enter Leaves:")
        if not ok1:
            return
        new_presents, ok2 = QInputDialog.getInt(self, "Presents", "Enter Presents:")
        if not ok2:
            return

        conn = connect()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE teachers
            SET leaves=?, presents=?
            WHERE id=?
        """, (new_leaves, new_presents, teacher_id))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Success", "Attendance Updated")
        self.load_teachers()

    # ==========================
    # Edit Teacher
    # ==========================
    def edit_teacher(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Error", "Select teacher first")
            return

        teacher_id = self.table.item(row, 0).text()

        new_name, ok1 = QInputDialog.getText(self, "Edit Name", "Enter Name:")
        if not ok1:
            return

        new_father, ok2 = QInputDialog.getText(self, "Edit Father Name", "Enter Father Name:")
        if not ok2:
            return

        # Select Class
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("SELECT id, class_name FROM classes")
        classes = cursor.fetchall()
        conn.close()
        class_names = [f"{c[0]} - {c[1]}" for c in classes]
        class_selection, ok3 = QInputDialog.getItem(self, "Select Class", "Class:", class_names, 0, False)
        if not ok3:
            return
        class_id = int(class_selection.split(" - ")[0])

        new_contact, ok4 = QInputDialog.getText(self, "Edit Contact", "Enter Contact:")
        if not ok4:
            new_contact = ""

        new_address, ok5 = QInputDialog.getText(self, "Edit Address", "Enter Address:")
        if not ok5:
            new_address = ""

        new_salary, ok6 = QInputDialog.getDouble(self, "Edit Monthly Salary", "Enter Monthly Salary:")
        if not ok6:
            return

        conn = connect()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE teachers
            SET name=?, father_name=?, class_id=?, contact=?, address=?, monthly_salary=?
            WHERE id=?
        """, (new_name, new_father, class_id, new_contact, new_address, new_salary, teacher_id))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Success", "Teacher Updated Successfully")
        self.load_teachers()

    # ==========================
    # Delete Teacher
    # ==========================
    def delete_teacher(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Error", "Select teacher first")
            return

        teacher_id = self.table.item(row, 0).text()

        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this teacher?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            conn = connect()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM teachers WHERE id=?", (teacher_id,))
            conn.commit()
            conn.close()
            QMessageBox.information(self, "Deleted", "Teacher Deleted Successfully")
            self.load_teachers()