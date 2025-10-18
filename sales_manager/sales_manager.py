import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import mysql.connector
from PyQt5.QtWidgets import QMessageBox, QHeaderView
from PyQt5.QtCore import Qt
from datetime import date

class SalesManager(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("💼 Gestion des Ventes")
        self.setGeometry(150, 150, 1000, 600)
        self.setMinimumSize(800, 500)
        
        # Style global
        self.setStyleSheet("""
            QWidget {
                background-color: #F5F7FA;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            QLabel {
                color: #2C3E50;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QLineEdit, QComboBox, QSpinBox {
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 8px 12px;
                background-color: white;
                font-size: 11px;
            }
            QLineEdit:focus, QComboBox:focus, QSpinBox:focus {
                border-color: #2196F3;
                background-color: #F8F9FA;
            }
        """
        )

        # Connexion DB
        try:
            self.conn = mysql.connector.connect(
                host="",
                user="",
                password="",
                database=""
            )
            self.cursor = self.conn.cursor()
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Erreur de connexion", f"Impossible de se connecter à la base de données:\n{err}")
            sys.exit(1)

        self.setup_ui()
        self.load_employees()
        self.load_products()
        self.load_sales()

    def setup_ui(self):
        main_layout = QtWidgets.QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        # Formulaire de vente
        form_frame = QtWidgets.QFrame()
        form_frame.setStyleSheet("QFrame { background-color: white; border-radius: 12px; border: 1px solid #E0E0E0; }")
        form_layout = QtWidgets.QFormLayout(form_frame)
        form_layout.setLabelAlignment(Qt.AlignRight)
        form_layout.setFormAlignment(Qt.AlignLeft)
        form_layout.setHorizontalSpacing(30)
        form_layout.setVerticalSpacing(20)

        self.product_combo = QtWidgets.QComboBox()
        self.employee_combo = QtWidgets.QComboBox()
        self.num_products_spin = QtWidgets.QSpinBox()
        self.num_products_spin.setMaximum(1000)
        self.total_price_field = QtWidgets.QLineEdit("0.00")
        self.total_price_field.setReadOnly(True)

        form_layout.addRow("📦 Produit:", self.product_combo)
        form_layout.addRow("👤 Employé:", self.employee_combo)
        form_layout.addRow("🔢 Quantité:", self.num_products_spin)
        form_layout.addRow("💰 Total:", self.total_price_field)

        main_layout.addWidget(form_frame)

        # Boutons d'action
        btn_layout = QtWidgets.QHBoxLayout()
        btn_layout.setSpacing(15)
        self.add_btn = QtWidgets.QPushButton("➕ Valider la vente")
        self.clear_btn = QtWidgets.QPushButton("🧹 Effacer")
        btn_layout.addStretch()
        btn_layout.addWidget(self.add_btn)
        btn_layout.addWidget(self.clear_btn)
        btn_layout.addStretch()
        main_layout.addLayout(btn_layout)

        # Table des ventes
        table_frame = QtWidgets.QFrame()
        table_frame.setStyleSheet("QFrame { background-color: white; border-radius: 12px; border: 1px solid #E0E0E0; }")
        table_layout = QtWidgets.QVBoxLayout(table_frame)

        self.table = QtWidgets.QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "🆔 ID", "📅 Date de vente", "💰 Total", "🔢 Qté", "📦 Produit", "👤 Employé"
        ])
        self.table.setEditTriggers(QtWidgets.QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QtWidgets.QTableWidget.SelectRows)
        self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setVisible(False)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.Stretch)
        header.setSectionResizeMode(5, QHeaderView.Stretch)

        table_layout.addWidget(self.table)
        main_layout.addWidget(table_frame, 1)

        self.setLayout(main_layout)

        # Connexions des signaux
        self.add_btn.clicked.connect(self.add_sale)
        self.clear_btn.clicked.connect(self.clear_fields)
        self.product_combo.currentIndexChanged.connect(self.update_total_price)
        self.num_products_spin.valueChanged.connect(self.update_total_price)

    def load_employees(self):
        self.employee_combo.clear()
        self.cursor.execute("SELECT id, CONCAT(name, ' ', last_name) FROM employees")
        self.employees = self.cursor.fetchall()
        for emp_id, emp_name in self.employees:
            self.employee_combo.addItem(emp_name, emp_id)

    def load_products(self):
        self.product_combo.clear()
        self.cursor.execute("SELECT id, name, price, quantity FROM products")
        self.products = self.cursor.fetchall()
        for prod_id, name, price, qty in self.products:
            self.product_combo.addItem(f"{name} - {price:.2f} € (Stock: {qty})", prod_id)
        self.update_total_price()

    def update_total_price(self):
        index = self.product_combo.currentIndex()
        if index < 0 or index >= len(self.products):
            self.total_price_field.setText("0.00")
            return
        price = self.products[index][2]
        quantity = self.num_products_spin.value()
        total = price * quantity
        self.total_price_field.setText(f"{total:.2f}")

    def load_sales(self):
        """Charge les ventes depuis la base et calcule le total à la volée"""
        self.table.setRowCount(0)
        sql = (
            "SELECT s.id, s.sale_date, "
            "(s.num_products * p.price) AS total, "
            "s.num_products, p.name, CONCAT(e.name, ' ', e.last_name) "
            "FROM sales s "
            "JOIN products p ON s.product_id = p.id "
            "JOIN employees e ON s.employee_id = e.id"
        )
        self.cursor.execute(sql)
        for row_num, row_data in enumerate(self.cursor.fetchall()):
            self.table.insertRow(row_num)
            for col_num, data in enumerate(row_data):
                item = QtWidgets.QTableWidgetItem(str(data))
                item.setTextAlignment(Qt.AlignCenter if col_num in (0,2,3) else Qt.AlignLeft)
                self.table.setItem(row_num, col_num, item)

    def add_sale(self):
        idx_prod = self.product_combo.currentIndex()
        idx_emp = self.employee_combo.currentIndex()
        if idx_prod < 0 or idx_emp < 0:
            QMessageBox.warning(self, "⚠️ Erreur", "Sélectionne un produit et un employé")
            return

        prod_id = self.product_combo.itemData(idx_prod)
        emp_id = self.employee_combo.itemData(idx_emp)
        num = self.num_products_spin.value()
        if num <= 0:
            QMessageBox.warning(self, "⚠️ Erreur", "La quantité doit être supérieure à 0")
            return

        stock = self.products[idx_prod][3]
        if num > stock:
            QMessageBox.warning(
                self, "⚠️ Erreur", f"Stock insuffisant ({stock} disponibles)"
            )
            return

        today = date.today()
        sql = (
            "INSERT INTO sales (employee_id, product_id, num_products, sale_date) "
            "VALUES (%s, %s, %s, %s)"
        )
        self.cursor.execute(sql, (emp_id, prod_id, num, today))
        # Mise à jour du stock
        self.cursor.execute(
            "UPDATE products SET quantity = quantity - %s WHERE id = %s",
            (num, prod_id)
        )
        self.conn.commit()
        self.load_sales()
        self.load_products()
        self.clear_fields()
        QMessageBox.information(self, "✅ Succès", "Vente enregistrée")

    def clear_fields(self):
        self.num_products_spin.setValue(0)
        self.total_price_field.setText("0.00")

# Lancement de l'application

def main():
    app = QtWidgets.QApplication(sys.argv)
    window = SalesManager()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
