from PyQt5.QtWidgets import *
from database import connect
from datetime import datetime
import os

try:
    from fpdf import FPDF
except:
    os.system("pip install fpdf")
    from fpdf import FPDF


class FinanceTab(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        # ========================
        # STUDENT FEE SECTION
        # ========================
        fee_group = QGroupBox("Student Fee Submission")
        fee_layout = QFormLayout()

        self.fee_student_id = QLineEdit()
        self.fee_student_name = QLineEdit()
        self.fee_student_name.setReadOnly(True)
        self.fee_monthly_fee = QSpinBox()
        self.fee_monthly_fee.setRange(0, 100000)

        # Month selection for fee
        self.fee_month = QComboBox()
        self.fee_month.addItems([
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ])

        fee_submit_btn = QPushButton("Submit Fee")
        fee_submit_btn.clicked.connect(self.submit_fee)

        fee_layout.addRow("Student ID:", self.fee_student_id)
        fee_layout.addRow("Name:", self.fee_student_name)
        fee_layout.addRow("Monthly Fee:", self.fee_monthly_fee)
        fee_layout.addRow("Month:", self.fee_month)
        fee_layout.addRow(fee_submit_btn)
        fee_group.setLayout(fee_layout)
        layout.addWidget(fee_group)

        # ========================
        # TEACHER SALARY SECTION
        # ========================
        salary_group = QGroupBox("Teacher Salary Submission")
        salary_layout = QFormLayout()

        self.salary_teacher_id = QLineEdit()
        self.salary_teacher_name = QLineEdit()
        self.salary_teacher_name.setReadOnly(True)
        self.salary_monthly_salary = QSpinBox()
        self.salary_monthly_salary.setRange(0, 100000)

        # Month selection for salary
        self.salary_month = QComboBox()
        self.salary_month.addItems([
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ])

        salary_submit_btn = QPushButton("Submit Salary")
        salary_submit_btn.clicked.connect(self.submit_salary)

        salary_layout.addRow("Teacher ID:", self.salary_teacher_id)
        salary_layout.addRow("Name:", self.salary_teacher_name)
        salary_layout.addRow("Salary:", self.salary_monthly_salary)
        salary_layout.addRow("Month:", self.salary_month)
        salary_layout.addRow(salary_submit_btn)
        salary_group.setLayout(salary_layout)
        layout.addWidget(salary_group)

        # Connect ID fields to auto-fill
        self.fee_student_id.textChanged.connect(self.fill_student_info)
        self.salary_teacher_id.textChanged.connect(self.fill_teacher_info)

        self.setLayout(layout)

        # Create invoice folders if not exists
        if not os.path.exists("invoices"):
            os.mkdir("invoices")
        if not os.path.exists("invoices/students"):
            os.mkdir("invoices/students")
        if not os.path.exists("invoices/teachers"):
            os.mkdir("invoices/teachers")

    # ========================
    # Auto-fill student info
    # ========================
    def fill_student_info(self):
        student_id = self.fee_student_id.text().strip()
        if not student_id.isdigit():
            self.fee_student_name.setText("")
            return

        conn = connect()
        cursor = conn.cursor()
        cursor.execute("SELECT name, monthly_fee, class_id FROM students WHERE id=?", (student_id,))
        data = cursor.fetchone()
        conn.close()
        if data:
            self.fee_student_name.setText(data[0])
            self.fee_monthly_fee.setValue(int(data[1]))
            self.student_class_id = data[2]  # Save class_id for invoice folder
        else:
            self.fee_student_name.setText("")
            self.student_class_id = None

    # ========================
    # Auto-fill teacher info
    # ========================
    def fill_teacher_info(self):
        teacher_id = self.salary_teacher_id.text().strip()
        if not teacher_id.isdigit():
            self.salary_teacher_name.setText("")
            return

        conn = connect()
        cursor = conn.cursor()
        cursor.execute("SELECT name, monthly_salary FROM teachers WHERE id=?", (teacher_id,))
        data = cursor.fetchone()
        conn.close()
        if data:
            self.salary_teacher_name.setText(data[0])
            self.salary_monthly_salary.setValue(int(data[1]))
        else:
            self.salary_teacher_name.setText("")

    # ========================
    # Submit Fee
    # ========================
    def submit_fee(self):
        student_id = self.fee_student_id.text().strip()
        amount = self.fee_monthly_fee.value()
        month = self.fee_month.currentText()
        if not student_id.isdigit() or not amount:
            QMessageBox.warning(self, "Error", "Invalid student ID or amount")
            return

        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn = connect()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO fees (student_id, amount, date) VALUES (?, ?, ?)",
                       (student_id, amount, date))
        cursor.execute("UPDATE students SET last_paid_month=? WHERE id=?", (month, student_id))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Success", "Fee submitted successfully")
        self.generate_fee_invoice(student_id, amount, date, month)

        self.fee_student_id.clear()
        self.fee_student_name.clear()
        self.fee_monthly_fee.setValue(0)

    # ========================
    # Submit Salary
    # ========================
    def submit_salary(self):
        teacher_id = self.salary_teacher_id.text().strip()
        amount = self.salary_monthly_salary.value()
        month = self.salary_month.currentText()
        if not teacher_id.isdigit() or not amount:
            QMessageBox.warning(self, "Error", "Invalid teacher ID or amount")
            return

        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn = connect()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO salary (teacher_id, amount, date) VALUES (?, ?, ?)",
                       (teacher_id, amount, date))
        cursor.execute("UPDATE teachers SET last_salary_paid_month=? WHERE id=?", (month, teacher_id))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Success", "Salary submitted successfully")
        self.generate_salary_invoice(teacher_id, amount, date, month)

        self.salary_teacher_id.clear()
        self.salary_teacher_name.clear()
        self.salary_monthly_salary.setValue(0)

    def generate_fee_invoice(self, student_id, amount, date, month):
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("SELECT name, father_name, class_id FROM students WHERE id=?", (student_id,))
        data = cursor.fetchone()
        conn.close()

        if not data:
            return

        name, father_name, class_id = data

        folder = f"invoices/students/Class_{class_id}"
        if not os.path.exists(folder):
            os.makedirs(folder)

        # HALF A4 LANDSCAPE STYLE
        pdf = FPDF("L", "mm", (148.5, 210))  # Landscape half A4
        pdf.add_page()

        def draw_copy(x_start, label):

            box_width = 100
            center_x = x_start + (box_width / 2)

            pdf.set_xy(x_start, 10)

            # ===== MADARASA NAME =====
            pdf.set_font("Arial", "B", 12)
            pdf.set_x(x_start)
            pdf.cell(box_width, 6, "MADARASA ROZA TUL QURAN", ln=True, align="C")

            # ===== LOGO UNDER NAME =====
            # Put your logo in same project folder and just use filename
            # Adjust width if needed
            pdf.image("pic.jpg", x=center_x -10  , y=18, w=24)  #- 12

            # Move cursor below logo manually
            pdf.set_y(40)

            # ===== FEE VOUCHER TITLE =====
            pdf.set_x(x_start)
            pdf.set_font("Arial", "BU", 11)
            pdf.cell(box_width, 6, "FEE VOUCHER", ln=True, align="C")

            pdf.ln(3)

            # ===== COPY LABEL =====
            pdf.set_font("Arial", "", 9)
            pdf.set_x(x_start)
            pdf.cell(box_width, 5, label, ln=True, align="R")

            pdf.ln(2)

            # ===== DETAILS =====
            pdf.set_x(x_start)
            pdf.cell(box_width, 5, f"Name: {name}", ln=True)

            pdf.set_x(x_start)
            pdf.cell(box_width, 5, f"Father: {father_name}", ln=True)

            pdf.set_x(x_start)
            pdf.cell(box_width, 5, f"Class: {class_id}", ln=True)

            pdf.set_x(x_start)
            pdf.cell(box_width, 5, f"Month: {month}", ln=True)

            pdf.set_x(x_start)
            pdf.cell(box_width, 5, f"Amount: {amount}", ln=True)

            pdf.set_x(x_start)
            pdf.cell(box_width, 5, f"Date: {date}", ln=True)

            pdf.ln(4)

            pdf.set_x(x_start)
            pdf.cell(box_width, 5, "Principal Sign: ____________", ln=True)

            pdf.set_x(x_start)
            pdf.cell(box_width, 5, "Contact: 123", ln=True)

            # ===== BORDER BOX =====
            pdf.rect(x_start, 5, box_width, 135)

        # LEFT SIDE
        draw_copy(5, "Student Copy")

        # RIGHT SIDE
        draw_copy(105, "Office Copy")

        filename = f"{folder}/fee_{student_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}.pdf"
        pdf.output(filename)

    def generate_salary_invoice(self, teacher_id, amount, date, month):
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("SELECT name, father_name, class_id FROM teachers WHERE id=?", (teacher_id,))
        data = cursor.fetchone()
        conn.close()

        if not data:
            return

        name, father_name, class_id = data

        folder = "invoices/teachers"
        if not os.path.exists(folder):
            os.makedirs(folder)

        pdf = FPDF("L", "mm", (148.5, 210))
        pdf.add_page()

        def draw_copy(x_start, label):

            box_width = 100
            center_x = x_start + (box_width / 2)

            pdf.set_xy(x_start, 10)

            # ===== MADARASA NAME =====
            pdf.set_font("Arial", "B", 12)
            pdf.set_x(x_start)
            pdf.cell(box_width, 6, "MADARASA ROZA TUL QURAN", ln=True, align="C")

            # ===== LOGO UNDER NAME =====
            # Make sure pic.jpg is in same project folder
            pdf.image("pic.jpg", x=center_x -10 , y=18, w=24)

            # Move cursor below logo
            pdf.set_y(40)

            # ===== SALARY VOUCHER TITLE =====
            pdf.set_x(x_start)
            pdf.set_font("Arial", "BU", 11)
            pdf.cell(box_width, 6, "SALARY VOUCHER", ln=True, align="C")

            pdf.ln(3)

            # ===== COPY LABEL =====
            pdf.set_font("Arial", "", 9)
            pdf.set_x(x_start)
            pdf.cell(box_width, 5, label, ln=True, align="R")

            pdf.ln(2)

            # ===== DETAILS =====
            pdf.set_x(x_start)
            pdf.cell(box_width, 5, f"Teacher Name: {name}", ln=True)

            pdf.set_x(x_start)
            pdf.cell(box_width, 5, f"Father Name: {father_name}", ln=True)

            pdf.set_x(x_start)
            pdf.cell(box_width, 5, f"Class: {class_id}", ln=True)

            pdf.set_x(x_start)
            pdf.cell(box_width, 5, f"Month Paid: {month}", ln=True)

            pdf.set_x(x_start)
            pdf.cell(box_width, 5, f"Amount: {amount}", ln=True)

            pdf.set_x(x_start)
            pdf.cell(box_width, 5, f"Date: {date}", ln=True)

            pdf.ln(4)

            pdf.set_x(x_start)
            pdf.cell(box_width, 5, "Principal Sign: ____________", ln=True)

            pdf.set_x(x_start)
            pdf.cell(box_width, 5, "Contact: 123", ln=True)

            # ===== BORDER BOX =====
            pdf.rect(x_start, 5, box_width, 135)
        draw_copy(5, "Teacher Copy")
        draw_copy(105, "Office Copy")

        filename = f"{folder}/salary_{teacher_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}.pdf"
        pdf.output(filename)