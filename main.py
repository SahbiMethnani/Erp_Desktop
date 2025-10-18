import sys
from PyQt5 import QtWidgets, QtCore, QtGui
from HR_manager.HR_management import EmployeeManager
from product_manager.product_manager import ProductManager
from sales_manager.sales_manager import SalesManager
from stats_manager.stats_manager import StatsWindow

class MainApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("📊 Sales Inventory Management")
        self.setGeometry(100, 100, 900, 600)
        self.setMinimumSize(700, 500)

        # Global style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #F5F7FA;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            QLabel#headerLabel {
                color: #2C3E50;
                font-size: 24px;
                font-weight: bold;
                margin-bottom: 20px;
            }
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 15px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QFrame#menuFrame {
                background-color: white;
                border-radius: 12px;
                border: 1px solid #E0E0E0;
            }
        """)

        central_widget = QtWidgets.QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QtWidgets.QVBoxLayout(central_widget)
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(25)

        image_label = QtWidgets.QLabel()
        pixmap = QtGui.QPixmap(r"logo.png")
        if not pixmap.isNull():
            scaled = pixmap.scaledToWidth(200, QtCore.Qt.SmoothTransformation)
            image_label.setPixmap(scaled)
        image_label.setAlignment(QtCore.Qt.AlignCenter)
        main_layout.addWidget(image_label)

        header = QtWidgets.QLabel("Bienvenue dans le Mini ERP")
        header.setObjectName("headerLabel")
        header.setAlignment(QtCore.Qt.AlignCenter)
        main_layout.addWidget(header)

        menu_frame = QtWidgets.QFrame()
        menu_frame.setObjectName("menuFrame")
        menu_layout = QtWidgets.QHBoxLayout(menu_frame)
        menu_layout.setSpacing(40)
        menu_layout.setContentsMargins(20, 20, 20, 20)

        self.employee_btn = QtWidgets.QPushButton("👥 Gérer les Employés")
        self.product_btn = QtWidgets.QPushButton("📦 Gérer les Produits")
        self.sales_btn = QtWidgets.QPushButton("💰 Gérer les Ventes")
        self.stat_btn = QtWidgets.QPushButton("📊 Consulter les statistiques")

        menu_layout.addStretch()
        menu_layout.addWidget(self.employee_btn)
        menu_layout.addWidget(self.product_btn)
        menu_layout.addWidget(self.sales_btn)
        menu_layout.addWidget(self.stat_btn)  # ✅ Ajout du bouton stats
        menu_layout.addStretch()

        main_layout.addWidget(menu_frame)

        # Signal connections
        self.employee_btn.clicked.connect(self.show_employees)
        self.product_btn.clicked.connect(self.show_products)
        self.sales_btn.clicked.connect(self.show_sales)
        self.stat_btn.clicked.connect(self.show_stat)

    def show_employees(self):
        self.emp_window = EmployeeManager()
        self.emp_window.show()

    def show_products(self):
        self.prod_window = ProductManager()
        self.prod_window.show()

    def show_sales(self):
        self.sales_window = SalesManager()
        self.sales_window.show()

    def show_stat(self):
        self.stat_window = StatsWindow()
        self.stat_window.show()

def main():
    app = QtWidgets.QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
