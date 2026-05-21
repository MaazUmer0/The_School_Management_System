# from PyQt5.QtWidgets import QMainWindow, QTabWidget
# from modules.classes_tab import ClassesTab
# from modules.teachers_tab import TeachersTab
# from modules.finance_tab import FinanceTab
# from modules.search_tab import SearchTab
# from modules.inventory_tab import InventoryTab


# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()

#         self.setWindowTitle("Madarasa Roza Tul Quran")
#         self.setGeometry(100, 100, 1200, 700)

#         self.tabs = QTabWidget()

#         # Store ClassesTab as object
#         self.classes_tab = ClassesTab()
#         self.tabs.addTab(self.classes_tab, "Classes")

#         self.teachers_tab = TeachersTab()
#         self.tabs.addTab(self.teachers_tab, "Teachers")
#         self.finance_tab = FinanceTab()
#         self.tabs.addTab(self.finance_tab, "Finance")
#         self.search_tab = SearchTab()
#         self.tabs.addTab(self.search_tab, "Search")
#         self.inventory_tab = InventoryTab()
#         self.tabs.addTab(self.inventory_tab, "Inventory")

#         # Refresh ClassesTab whenever switched
#         self.tabs.currentChanged.connect(self.refresh_tabs)

#         self.setCentralWidget(self.tabs)

#     def refresh_tabs(self):
#         # Tab index 0 = Classes
#         if self.tabs.currentIndex() == 0:
#             self.classes_tab.load_classes()

from PyQt5.QtWidgets import QMainWindow, QTabWidget
from modules.classes_tab import ClassesTab
from modules.teachers_tab import TeachersTab
from modules.finance_tab import FinanceTab
from modules.search_tab import SearchTab
from modules.inventory_tab import InventoryTab

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Madarasa Roza Tul Quran")
        self.setGeometry(100, 100, 1200, 700)

        # ----------------------------
        # Apply global light-blue theme
        # ----------------------------
        self.setStyleSheet("""
        QWidget {
            background-color: #e6f2ff;   /* Light blue background */
            font-family: 'Segoe UI';
        }
        QGroupBox {
            border: 2px solid #80bfff;
            border-radius: 10px;
            background-color: #cce6ff;
            margin-top: 15px;
        }
        QGroupBox:title {
            subcontrol-origin: margin;
            subcontrol-position: top center;
            padding: 0 3px;
            color: #0059b3; /* Dark blue */
            font-weight: bold;
        }
        QPushButton {
            background-color: #3399ff;
            color: white;
            border-radius: 5px;
            font-weight: bold;
            padding: 5px;
        }
        QPushButton:hover {
            background-color: #2673cc;
        }
        QLineEdit, QSpinBox, QComboBox {
            border: 1px solid #80bfff;
            border-radius: 5px;
            padding: 3px;
        }
        QLabel {
            color: #0059b3;
        }
        QTabWidget::pane {
            border: 2px solid #80bfff;
            border-radius: 8px;
        }
        QTabBar::tab {
            background: #cce6ff;
            padding: 8px;
            border: 1px solid #80bfff;
            border-radius: 5px;
            margin-right: 2px;
        }
        QTabBar::tab:selected {
            background: #3399ff;
            color: white;
        }
        """)
        # ----------------------------

        self.tabs = QTabWidget()

        # Store ClassesTab as object
        self.classes_tab = ClassesTab()
        self.tabs.addTab(self.classes_tab, "Classes")

        self.teachers_tab = TeachersTab()
        self.tabs.addTab(self.teachers_tab, "Teachers")

        self.finance_tab = FinanceTab()
        self.tabs.addTab(self.finance_tab, "Finance")

        self.search_tab = SearchTab()
        self.tabs.addTab(self.search_tab, "Search")

        self.inventory_tab = InventoryTab()
        self.tabs.addTab(self.inventory_tab, "Inventory")

        # Refresh ClassesTab whenever switched
        self.tabs.currentChanged.connect(self.refresh_tabs)

        self.setCentralWidget(self.tabs)

    def refresh_tabs(self):
        # Tab index 0 = Classes
        if self.tabs.currentIndex() == 0:
            self.classes_tab.load_classes()