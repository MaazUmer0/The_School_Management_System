from PyQt5.QtWidgets import *
from database import connect

class SearchTab(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        # Search Input
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Enter Student or Teacher ID/Name")
        self.search_input.returnPressed.connect(self.perform_search)  # Press Enter to search
        layout.addWidget(self.search_input)

        # Results Table
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "ID", "Type", "Name", "Father Name", "Leaves",
            "Presents", "Contact / Class", "Monthly Fee / Salary"
        ])
        layout.addWidget(self.table)

        # Update Button
        update_btn = QPushButton("Update Leaves & Presents")
        update_btn.clicked.connect(self.update_attendance)
        layout.addWidget(update_btn)

        self.setLayout(layout)

    # ========================
    # Perform Search
    # ========================
    def perform_search(self):
        keyword = self.search_input.text().strip()
        if not keyword:
            return

        conn = connect()
        cursor = conn.cursor()

        # Search Students
        if keyword.isdigit():
            cursor.execute("""
                SELECT s.id, 'Student', s.name, s.father_name, s.leaves, s.presents, c.class_name, s.monthly_fee
                FROM students s
                JOIN classes c ON s.class_id = c.id
                WHERE s.id = ?
            """, (keyword,))
        else:
            cursor.execute("""
                SELECT s.id, 'Student', s.name, s.father_name, s.leaves, s.presents, c.class_name, s.monthly_fee
                FROM students s
                JOIN classes c ON s.class_id = c.id
                WHERE s.name LIKE ?
            """, (f"%{keyword}%",))
        students = cursor.fetchall()

        # Search Teachers
        if keyword.isdigit():
            cursor.execute("""
                SELECT t.id, 'Teacher', t.name, t.father_name, t.leaves, t.presents, t.contact, t.monthly_salary
                FROM teachers t
                WHERE t.id = ?
            """, (keyword,))
        else:
            cursor.execute("""
                SELECT t.id, 'Teacher', t.name, t.father_name, t.leaves, t.presents, t.contact, t.monthly_salary
                FROM teachers t
                WHERE t.name LIKE ?
            """, (f"%{keyword}%",))
        teachers = cursor.fetchall()

        conn.close()

        # Merge results
        results = students + teachers

        self.table.setRowCount(len(results))
        for row_idx, row_data in enumerate(results):
            for col_idx, col_data in enumerate(row_data):
                self.table.setItem(row_idx, col_idx, QTableWidgetItem(str(col_data)))

    # ========================
    # Update Leaves & Presents
    # ========================
    def update_attendance(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Error", "Select a row first")
            return

        record_type = self.table.item(row, 1).text()
        record_id = self.table.item(row, 0).text()

        new_leaves = QInputDialog.getInt(self, "Leaves", "Enter Leaves:")[0]
        new_presents = QInputDialog.getInt(self, "Presents", "Enter Presents:")[0]

        conn = connect()
        cursor = conn.cursor()
        if record_type == "Student":
            cursor.execute("""
                UPDATE students SET leaves=?, presents=? WHERE id=?
            """, (new_leaves, new_presents, record_id))
        else:
            cursor.execute("""
                UPDATE teachers SET leaves=?, presents=? WHERE id=?
            """, (new_leaves, new_presents, record_id))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Success", "Attendance updated successfully")
        self.perform_search()  # Refresh the table