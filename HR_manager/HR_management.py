import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import mysql.connector
from PyQt5.QtWidgets import QMessageBox, QHeaderView, QSizePolicy
from PyQt5.QtCore import Qt

class ModernButton(QtWidgets.QPushButton):
    def __init__(self, text, color="#2196F3", hover_color="#1976D2"):
        super().__init__(text)
        self.color = color
        self.hover_color = hover_color
        self.setMinimumHeight(40)
        self.setFont(QtGui.QFont("Arial", 10, QtGui.QFont.Bold))
        self.setCursor(Qt.PointingHandCursor)
        self.update_style()
        
    def update_style(self):
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {self.color};
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {self.hover_color};
                transform: translateY(-2px);
            }}
            QPushButton:pressed {{
                background-color: {self.hover_color};
                transform: translateY(0px);
            }}
        """)

class ModernLineEdit(QtWidgets.QLineEdit):
    def __init__(self, placeholder=""):
        super().__init__()
        self.setPlaceholderText(placeholder)
        self.setMinimumHeight(40)
        self.setFont(QtGui.QFont("Arial", 10))
        self.setStyleSheet("""
            QLineEdit {
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 11px;
                background-color: white;
            }
            QLineEdit:focus {
                border-color: #2196F3;
                background-color: #F8F9FA;
            }
            QLineEdit:read-only {
                background-color: #F5F5F5;
                color: #666;
            }
        """)

class EmployeeManager(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🏢 Gestion des Ressources Humaines")
        self.setGeometry(100, 100, 1000, 700)
        self.setMinimumSize(900, 600)
        
        # Style de l'application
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
        """)

        # Icône de l'application
        self.setWindowIcon(self.create_icon())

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
        self.load_data()

    def create_icon(self):
        """Crée une icône personnalisée pour l'application"""
        pixmap = QtGui.QPixmap(32, 32)
        pixmap.fill(Qt.transparent)
        painter = QtGui.QPainter(pixmap)
        painter.setRenderHint(QtGui.QPainter.Antialiasing)
        painter.setBrush(QtGui.QBrush(QtGui.QColor("#2196F3")))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(0, 0, 32, 32)
        painter.setPen(QtGui.QPen(Qt.white, 2))
        painter.setFont(QtGui.QFont("Arial", 14, QtGui.QFont.Bold))
        painter.drawText(pixmap.rect(), Qt.AlignCenter, "HR")
        painter.end()
        return QtGui.QIcon(pixmap)

    def setup_ui(self):
        main_layout = QtWidgets.QHBoxLayout()
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Panel de gauche - Formulaire
        left_panel = self.create_form_panel()
        left_panel.setMaximumWidth(350)
        left_panel.setMinimumWidth(320)

        # Panel de droite - Table
        right_panel = self.create_table_panel()

        main_layout.addWidget(left_panel)
        main_layout.addWidget(right_panel, 1)

        self.setLayout(main_layout)

    def create_form_panel(self):
        """Crée le panel de formulaire avec un design moderne"""
        panel = QtWidgets.QFrame()
        panel.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                border: 1px solid #E0E0E0;
            }
        """)
        panel.setFrameStyle(QtWidgets.QFrame.Box)
        
        layout = QtWidgets.QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(25, 25, 25, 25)

        # Titre du formulaire
        title = QtWidgets.QLabel("📝 Informations Employé")
        title.setFont(QtGui.QFont("Arial", 16, QtGui.QFont.Bold))
        title.setStyleSheet("color: #2C3E50; margin-bottom: 10px;")
        layout.addWidget(title)

        # Ligne de séparation
        line = QtWidgets.QFrame()
        line.setFrameShape(QtWidgets.QFrame.HLine)
        line.setStyleSheet("background-color: #E0E0E0; height: 1px; margin: 10px 0;")
        layout.addWidget(line)

        # Champs du formulaire
        form_layout = QtWidgets.QVBoxLayout()
        form_layout.setSpacing(15)

        # ID Field
        id_label = QtWidgets.QLabel("🆔 ID Employé")
        self.id_field = ModernLineEdit("ID automatique")
        self.id_field.setReadOnly(True)
        form_layout.addWidget(id_label)
        form_layout.addWidget(self.id_field)

        # Name Field
        name_label = QtWidgets.QLabel("👤 Nom")
        self.name_field = ModernLineEdit("Entrez le nom")
        form_layout.addWidget(name_label)
        form_layout.addWidget(self.name_field)

        # Last Name Field
        lastname_label = QtWidgets.QLabel("👤 Prénom")
        self.last_name_field = ModernLineEdit("Entrez le prénom")
        form_layout.addWidget(lastname_label)
        form_layout.addWidget(self.last_name_field)

        # Position Field
        position_label = QtWidgets.QLabel("💼 Poste")
        self.position_field = ModernLineEdit("Entrez le poste")
        form_layout.addWidget(position_label)
        form_layout.addWidget(self.position_field)

        layout.addLayout(form_layout)

        # Spacer
        layout.addItem(QtWidgets.QSpacerItem(20, 20, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # Boutons d'action
        self.create_action_buttons(layout)

        panel.setLayout(layout)
        return panel

    def create_action_buttons(self, layout):
        """Crée les boutons d'action avec un design moderne"""
        buttons_layout = QtWidgets.QVBoxLayout()
        buttons_layout.setSpacing(12)

        # Bouton Ajouter
        self.add_btn = ModernButton("➕ Ajouter Employé", "#4CAF50", "#45A049")
        buttons_layout.addWidget(self.add_btn)

        # Bouton Mettre à jour
        self.update_btn = ModernButton("🔄 Mettre à Jour", "#FF9800", "#F57C00")
        buttons_layout.addWidget(self.update_btn)

        # Bouton Supprimer
        self.delete_btn = ModernButton("🗑️ Supprimer", "#F44336", "#D32F2F")
        buttons_layout.addWidget(self.delete_btn)

        # Bouton Effacer
        self.clear_btn = ModernButton("🧹 Effacer Champs", "#607D8B", "#546E7A")
        buttons_layout.addWidget(self.clear_btn)

        layout.addLayout(buttons_layout)

        # Connexions des signaux
        self.add_btn.clicked.connect(self.add_employee)
        self.update_btn.clicked.connect(self.update_employee)
        self.delete_btn.clicked.connect(self.delete_employee)
        self.clear_btn.clicked.connect(self.clear_fields)

    def create_table_panel(self):
        """Crée le panel de table avec un design moderne"""
        panel = QtWidgets.QFrame()
        panel.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                border: 1px solid #E0E0E0;
            }
        """)
        
        layout = QtWidgets.QVBoxLayout()
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(15)

        # Titre et statistiques
        header_layout = QtWidgets.QHBoxLayout()
        
        title = QtWidgets.QLabel("📊 Liste des Employés")
        title.setFont(QtGui.QFont("Arial", 16, QtGui.QFont.Bold))
        title.setStyleSheet("color: #2C3E50;")
        
        self.stats_label = QtWidgets.QLabel("Total: 0 employés")
        self.stats_label.setStyleSheet("""
            background-color: #E3F2FD;
            color: #1976D2;
            padding: 8px 16px;
            border-radius: 20px;
            font-weight: bold;
        """)
        
        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.stats_label)
        
        layout.addLayout(header_layout)

        # Table
        self.table = QtWidgets.QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["🆔 ID", "👤 Nom", "👤 Prénom", "💼 Poste", "📅 Créé le"])
        
        # Style de la table
        self.table.setStyleSheet("""
            QTableWidget {
                gridline-color: #E0E0E0;
                border: 1px solid #E0E0E0;
                border-radius: 8px;
                background-color: white;
                selection-background-color: #E3F2FD;
            }
            QTableWidget::item {
                padding: 12px;
                border-bottom: 1px solid #F0F0F0;
            }
            QTableWidget::item:selected {
                background-color: #E3F2FD;
                color: #1976D2;
            }
            QHeaderView::section {
                background-color: #F8F9FA;
                padding: 12px;
                border: none;
                border-bottom: 2px solid #2196F3;
                font-weight: bold;
                color: #2C3E50;
            }
        """)
        
        # Configuration de la table
        self.table.setEditTriggers(QtWidgets.QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QtWidgets.QTableWidget.SelectRows)
        self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setVisible(False)
        
        # Ajustement des colonnes
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)  # ID
        header.setSectionResizeMode(1, QHeaderView.Stretch)           # Nom
        header.setSectionResizeMode(2, QHeaderView.Stretch)           # Prénom
        header.setSectionResizeMode(3, QHeaderView.Stretch)           # Poste
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)  # Date
        
        layout.addWidget(self.table)
        
        # Connexion du signal
        self.table.cellClicked.connect(self.fill_fields)
        
        panel.setLayout(layout)
        return panel

    def load_data(self):
        """Charge les données avec gestion d'erreur améliorée"""
        try:
            self.table.setRowCount(0)
            self.cursor.execute("SELECT * FROM employees ORDER BY id DESC")
            employees = self.cursor.fetchall()
            
            for row_number, row_data in enumerate(employees):
                self.table.insertRow(row_number)
                for column_number, data in enumerate(row_data):
                    item = QtWidgets.QTableWidgetItem(str(data))
                    item.setTextAlignment(Qt.AlignCenter)
                    self.table.setItem(row_number, column_number, item)
            
            # Mise à jour des statistiques
            self.stats_label.setText(f"Total: {len(employees)} employé{'s' if len(employees) > 1 else ''}")
            
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Erreur", f"Erreur lors du chargement des données:\n{err}")

    def add_employee(self):
        name = self.name_field.text().strip()
        last_name = self.last_name_field.text().strip()
        position = self.position_field.text().strip()

        if not all([name, last_name, position]):
            QMessageBox.warning(self, "⚠️ Champs manquants", 
                              "Veuillez remplir tous les champs obligatoires:\n• Nom\n• Prénom\n• Poste")
            return

        try:
            sql = "INSERT INTO employees (name, last_name, position) VALUES (%s, %s, %s)"
            self.cursor.execute(sql, (name, last_name, position))
            self.conn.commit()
            self.load_data()
            self.clear_fields()
            QMessageBox.information(self, "✅ Succès", f"Employé {name} {last_name} ajouté avec succès!")
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "❌ Erreur", f"Erreur lors de l'ajout:\n{err}")

    def update_employee(self):
        emp_id = self.id_field.text()
        if not emp_id:
            QMessageBox.warning(self, "⚠️ Sélection manquante", 
                              "Veuillez sélectionner un employé dans la table pour le mettre à jour.")
            return

        name = self.name_field.text().strip()
        last_name = self.last_name_field.text().strip()
        position = self.position_field.text().strip()

        if not all([name, last_name, position]):
            QMessageBox.warning(self, "⚠️ Champs manquants", 
                              "Veuillez remplir tous les champs obligatoires.")
            return

        try:
            sql = "UPDATE employees SET name=%s, last_name=%s, position=%s WHERE id=%s"
            self.cursor.execute(sql, (name, last_name, position, emp_id))
            self.conn.commit()
            self.load_data()
            self.clear_fields()
            QMessageBox.information(self, "✅ Succès", f"Employé ID {emp_id} mis à jour avec succès!")
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "❌ Erreur", f"Erreur lors de la mise à jour:\n{err}")

    def delete_employee(self):
        emp_id = self.id_field.text()
        if not emp_id:
            QMessageBox.warning(self, "⚠️ Sélection manquante", 
                              "Veuillez sélectionner un employé dans la table pour le supprimer.")
            return

        name = self.name_field.text()
        last_name = self.last_name_field.text()
        
        # Boîte de dialogue de confirmation personnalisée
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Question)
        msg.setWindowTitle("🗑️ Confirmation de suppression")
        msg.setText(f"Êtes-vous sûr de vouloir supprimer l'employé:")
        msg.setInformativeText(f"• ID: {emp_id}\n• Nom: {name} {last_name}")
        msg.setDetailedText("Cette action est irréversible.")
        msg.setStandardButtons(QMessageBox.Yes | QMessageBox.Cancel)
        msg.setDefaultButton(QMessageBox.Cancel)
        
        reply = msg.exec_()
        
        if reply == QMessageBox.Yes:
            try:
                sql = "DELETE FROM employees WHERE id=%s"
                self.cursor.execute(sql, (emp_id,))
                self.conn.commit()
                self.load_data()
                self.clear_fields()
                QMessageBox.information(self, "✅ Succès", f"Employé {name} {last_name} supprimé avec succès!")
            except mysql.connector.Error as err:
                QMessageBox.critical(self, "❌ Erreur", f"Erreur lors de la suppression:\n{err}")

    def clear_fields(self):
        """Efface tous les champs du formulaire"""
        self.id_field.clear()
        self.name_field.clear()
        self.last_name_field.clear()
        self.position_field.clear()
        self.name_field.setFocus()  # Met le focus sur le premier champ

    def fill_fields(self, row, column):
        """Remplit les champs avec les données de la ligne sélectionnée"""
        if row >= 0:
            self.id_field.setText(self.table.item(row, 0).text())
            self.name_field.setText(self.table.item(row, 1).text())
            self.last_name_field.setText(self.table.item(row, 2).text())
            self.position_field.setText(self.table.item(row, 3).text())

    def closeEvent(self, event):
        """Ferme proprement la connexion à la base de données"""
        if hasattr(self, 'conn') and self.conn.is_connected():
            self.cursor.close()
            self.conn.close()
        event.accept()

def main():
    app = QtWidgets.QApplication(sys.argv)
    
    # Style global de l'application
    app.setStyle('Fusion')
    
    # Palette de couleurs moderne
    palette = QtGui.QPalette()
    palette.setColor(QtGui.QPalette.Window, QtGui.QColor(245, 247, 250))
    palette.setColor(QtGui.QPalette.WindowText, QtGui.QColor(44, 62, 80))
    app.setPalette(palette)
    
    window = EmployeeManager()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()