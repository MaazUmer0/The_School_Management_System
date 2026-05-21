from PyQt5.QtWidgets import *
from PyQt5.QtGui import QFont, QPixmap
from PyQt5.QtCore import Qt
import sys

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Madarsa Login")
        self.setMinimumSize(500, 400)  # Resizable window
        self.setStyleSheet("background-color: #e6f2ff;")  # Light blue theme

        self.login_success = False  # <-- Flag to check login

        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)

        # ---------- Madarsa Name ----------
        self.title_label = QLabel("MADARASA ROZA TUL QURAN")
        self.title_label.setFont(QFont("Segoe UI", 20, QFont.Bold))
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setStyleSheet("color: #0059b3;")  # Darker blue
        layout.addWidget(self.title_label)

        # ---------- Logo ----------
        self.logo_label = QLabel()
        pixmap = QPixmap(r"C:\Users\ALW-INVOICE\Documents\Custom\sms\ac.jpg")
        pixmap = pixmap.scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.logo_label.setPixmap(pixmap)
        self.logo_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.logo_label)

        # ---------- Login Box ----------
        login_box = QGroupBox()
        login_box.setStyleSheet(
            """
            QGroupBox {
                border: 2px solid #80bfff;
                border-radius: 10px;
                background-color: #cce6ff;
            }
            """
        )
        login_layout = QFormLayout()
        login_layout.setLabelAlignment(Qt.AlignRight)
        login_layout.setFormAlignment(Qt.AlignCenter)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        self.username_input.setFixedHeight(30)
        self.username_input.setStyleSheet("border: 1px solid #80bfff; border-radius: 5px; padding: 3px;")

        self.code_input = QLineEdit()
        self.code_input.setPlaceholderText("Code")
        self.code_input.setEchoMode(QLineEdit.Password)
        self.code_input.setFixedHeight(30)
        self.code_input.setStyleSheet("border: 1px solid #80bfff; border-radius: 5px; padding: 3px;")

        login_layout.addRow("Username:", self.username_input)
        login_layout.addRow("Code:", self.code_input)

        self.login_btn = QPushButton("Login")
        self.login_btn.setFixedHeight(35)
        self.login_btn.setStyleSheet(
            """
            QPushButton {
                background-color: #3399ff;
                color: white;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2673cc;
            }
            """
        )
        self.login_btn.clicked.connect(self.check_login)
        login_layout.addRow("", self.login_btn)

        login_box.setLayout(login_layout)
        layout.addWidget(login_box)

        self.setLayout(layout)

    def check_login(self):
        username = self.username_input.text().strip()
        code = self.code_input.text().strip()

        if username == "admin" and code == "2025":
            self.login_success = True  # <-- Flag set to True
            QMessageBox.information(self, "Success", "Login successful!")
            self.close()  # Close login window
        else:
            QMessageBox.warning(self, "Error", "Invalid username or code.")


# ----------- For testing login window alone -----------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec_())