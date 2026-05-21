import sys
from PyQt5.QtWidgets import QApplication
from database import create_tables
from main_window import MainWindow
from login_window import LoginWindow  # <-- import your login window

if __name__ == "__main__":
    create_tables()
    app = QApplication(sys.argv)

    # ---------- Show login first ----------
    login = LoginWindow()
    login.show()
    app.exec_()  # wait until login window closes

    # ---------- Check if login was successful ----------
    if login.login_success:
        # Open main dashboard
        window = MainWindow()
        window.show()
        sys.exit(app.exec_())
    else:
        # Exit app if login failed or window closed
        sys.exit()