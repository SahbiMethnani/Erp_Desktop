import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import mysql.connector
from PyQt5.QtWidgets import QMessageBox, QHeaderView, QSizePolicy, QComboBox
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

class ModernSpinBox(QtWidgets.QSpinBox):
    def __init__(self):
        super().__init__()
        self.setMinimumHeight(40)
        self.setMaximum(1000000)
        self.setFont(QtGui.QFont("Arial", 10))
        self.setStyleSheet("""
            QSpinBox {
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 11px;
                background-color: white;
            }
            QSpinBox:focus {
                border-color: #2196F3;
                background-color: #F8F9FA;
            }
            QSpinBox::up-button {
                subcontrol-origin: border;
                subcontrol-position: top right;
                width: 20px;
                border-left: 1px solid #E0E0E0;
                border-bottom: 1px solid #E0E0E0;
                border-top-right-radius: 6px;
                background-color: #F5F5F5;
            }
            QSpinBox::down-button {
                subcontrol-origin: border;
                subcontrol-position: bottom right;
                width: 20px;
                border-left: 1px solid #E0E0E0;
                border-top: 1px solid #E0E0E0;
                border-bottom-right-radius: 6px;
                background-color: #F5F5F5;
            }
            QSpinBox::up-button:hover, QSpinBox::down-button:hover {
                background-color: #E0E0E0;
            }
        """)

class ModernComboBox(QtWidgets.QComboBox):
    def __init__(self, items=None):
        super().__init__()
        if items:
            self.addItems(items)
        self.setMinimumHeight(40)
        self.setFont(QtGui.QFont("Arial", 10))
        self.setStyleSheet("""
            QComboBox {
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 11px;
                background-color: white;
                selection-background-color: #E3F2FD;
            }
            QComboBox:focus {
                border-color: #2196F3;
                background-color: #F8F9FA;
            }
            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 25px;
                border-left: 1px solid #E0E0E0;
                border-top-right-radius: 6px;
                border-bottom-right-radius: 6px;
                background-color: #F5F5F5;
            }
            QComboBox::down-arrow {
                image: none;
                border: 2px solid #666;
                width: 6px;
                height: 6px;
                border-top: none;
                border-left: none;
                transform: rotate(45deg);
                margin-top: -3px;
            }
            QComboBox QAbstractItemView {
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                background-color: white;
                selection-background-color: #E3F2FD;
            }
        """)

class ProductManager(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🛍️ Gestion des Produits")
        self.setGeometry(100, 100, 1200, 800)
        self.setMinimumSize(1000, 700)
        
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
                host="localhost",
                user="root",
                password="root",
                database="sales_inventory"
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
        painter.setBrush(QtGui.QBrush(QtGui.QColor("#FF9800")))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(0, 0, 32, 32)
        painter.setPen(QtGui.QPen(Qt.white, 2))
        painter.setFont(QtGui.QFont("Arial", 12, QtGui.QFont.Bold))
        painter.drawText(pixmap.rect(), Qt.AlignCenter, "📦")
        painter.end()
        return QtGui.QIcon(pixmap)

    def setup_ui(self):
        main_layout = QtWidgets.QHBoxLayout()
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Panel de gauche - Formulaire
        left_panel = self.create_form_panel()
        left_panel.setMaximumWidth(400)
        left_panel.setMinimumWidth(380)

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
        title = QtWidgets.QLabel("📝 Informations Produit")
        title.setFont(QtGui.QFont("Arial", 16, QtGui.QFont.Bold))
        title.setStyleSheet("color: #2C3E50; margin-bottom: 10px;")
        layout.addWidget(title)

        # Ligne de séparation
        line = QtWidgets.QFrame()
        line.setFrameShape(QtWidgets.QFrame.HLine)
        line.setStyleSheet("background-color: #E0E0E0; height: 1px; margin: 10px 0;")
        layout.addWidget(line)

        # Créer un widget scrollable pour le formulaire
        scroll_area = QtWidgets.QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: transparent;
            }
            QScrollBar:vertical {
                background-color: #F0F0F0;
                width: 8px;
                border-radius: 4px;
            }
            QScrollBar::handle:vertical {
                background-color: #C0C0C0;
                border-radius: 4px;
                min-height: 20px;
            }
        """)

        form_widget = QtWidgets.QWidget()
        form_layout = QtWidgets.QVBoxLayout(form_widget)
        form_layout.setSpacing(15)

        # Champs du formulaire
        self.create_form_fields(form_layout)

        scroll_area.setWidget(form_widget)
        layout.addWidget(scroll_area)

        # Spacer
        layout.addItem(QtWidgets.QSpacerItem(20, 10, QSizePolicy.Minimum, QSizePolicy.Fixed))

        # Boutons d'action
        self.create_action_buttons(layout)

        panel.setLayout(layout)
        return panel

    def create_form_fields(self, layout):
        """Crée tous les champs du formulaire"""
        # ID Field
        id_label = QtWidgets.QLabel("🆔 ID Produit")
        self.id_field = ModernLineEdit("ID automatique")
        self.id_field.setReadOnly(True)
        layout.addWidget(id_label)
        layout.addWidget(self.id_field)

        # Name Field
        name_label = QtWidgets.QLabel("📦 Nom du Produit *")
        name_label.setStyleSheet("color: #E74C3C; font-weight: bold;")
        self.name_field = ModernLineEdit("Entrez le nom du produit")
        layout.addWidget(name_label)
        layout.addWidget(self.name_field)

        # Price Field
        price_label = QtWidgets.QLabel("💰 Prix *")
        price_label.setStyleSheet("color: #E74C3C; font-weight: bold;")
        self.price_field = ModernLineEdit("0.00")
        layout.addWidget(price_label)
        layout.addWidget(self.price_field)

        # Quantity Field
        quantity_label = QtWidgets.QLabel("📊 Quantité en Stock")
        self.quantity_field = ModernSpinBox()
        layout.addWidget(quantity_label)
        layout.addWidget(self.quantity_field)

        # Season Field (ComboBox)
        season_label = QtWidgets.QLabel("🌍 Saison")
        self.season_field = ModernComboBox(["", "Printemps", "Été", "Automne", "Hiver", "Toute l'année"])
        layout.addWidget(season_label)
        layout.addWidget(self.season_field)

        # Type Field (ComboBox)
        type_label = QtWidgets.QLabel("🏷️ Type de Produit")
        self.type_field = ModernComboBox([
            "", "Vêtements", "Chaussures", "Accessoires", "Électronique", 
            "Maison", "Sport", "Beauté", "Livres", "Autre"
        ])
        layout.addWidget(type_label)
        layout.addWidget(self.type_field)

        # Sub-Type Field
        subtype_label = QtWidgets.QLabel("🔖 Sous-Type")
        self.sub_type_field = ModernLineEdit("Spécifiez le sous-type")
        layout.addWidget(subtype_label)
        layout.addWidget(self.sub_type_field)

        # Description Field (TextEdit)
        desc_label = QtWidgets.QLabel("📝 Description")
        self.description_field = QtWidgets.QTextEdit()
        self.description_field.setMaximumHeight(80)
        self.description_field.setPlaceholderText("Description détaillée du produit...")
        self.description_field.setStyleSheet("""
            QTextEdit {
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 11px;
                background-color: white;
                font-family: Arial;
            }
            QTextEdit:focus {
                border-color: #2196F3;
                background-color: #F8F9FA;
            }
        """)
        layout.addWidget(desc_label)
        layout.addWidget(self.description_field)

    def create_action_buttons(self, layout):
        """Crée les boutons d'action avec un design moderne"""
        buttons_layout = QtWidgets.QVBoxLayout()
        buttons_layout.setSpacing(12)

        # Bouton Ajouter
        self.add_btn = ModernButton("➕ Ajouter Produit", "#4CAF50", "#45A049")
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
        self.add_btn.clicked.connect(self.add_product)
        self.update_btn.clicked.connect(self.update_product)
        self.delete_btn.clicked.connect(self.delete_product)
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
        
        title = QtWidgets.QLabel("📊 Inventaire des Produits")
        title.setFont(QtGui.QFont("Arial", 16, QtGui.QFont.Bold))
        title.setStyleSheet("color: #2C3E50;")
        
        self.stats_label = QtWidgets.QLabel("Total: 0 produits")
        self.stats_label.setStyleSheet("""
            background-color: #E8F5E8;
            color: #4CAF50;
            padding: 8px 16px;
            border-radius: 20px;
            font-weight: bold;
        """)
        
        self.value_label = QtWidgets.QLabel("Valeur: 0.00 €")
        self.value_label.setStyleSheet("""
            background-color: #FFF3E0;
            color: #FF9800;
            padding: 8px 16px;
            border-radius: 20px;
            font-weight: bold;
        """)
        
        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.stats_label)
        header_layout.addWidget(self.value_label)
        
        layout.addLayout(header_layout)

        # Barre de recherche
        search_layout = QtWidgets.QHBoxLayout()
        search_label = QtWidgets.QLabel("🔍 Rechercher:")
        self.search_field = ModernLineEdit("Rechercher par nom, type, description...")
        self.search_field.textChanged.connect(self.filter_table)
        
        search_layout.addWidget(search_label)
        search_layout.addWidget(self.search_field)
        layout.addLayout(search_layout)

        # Table
        self.table = QtWidgets.QTableWidget()
        self.table.setColumnCount(9)
        self.table.setHorizontalHeaderLabels([
            "🆔 ID", "📦 Nom", "💰 Prix", "📊 Qté", 
            "🌍 Saison", "🏷️ Type", "🔖 S-Type", "📝 Description", "📅 Créé le"
        ])
        self.table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Interactive)
        self.table.setShowGrid(True)
        self.table.resizeColumnsToContents()


        
        # Style de la table
        self.table.setStyleSheet("""
            QTableWidget {
                gridline-color: #E0E0E0;
                border: 1px solid #E0E0E0;
                border-radius: 8px;
                background-color: white;
                selection-background-color: #E8F5E8;
            }
            QTableWidget::item {
                padding: 12px;
                border-bottom: 1px solid #F0F0F0;
            }
            QTableWidget::item:selected {
                background-color: #E8F5E8;
                color: #2E7D32;
            }
            QHeaderView::section {
                background-color: #F8F9FA;
                padding: 12px;
                border: none;
                border-bottom: 2px solid #4CAF50;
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
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)  # Prix
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)  # Qté
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)  # Saison
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)  # Type
        header.setSectionResizeMode(6, QHeaderView.ResizeToContents)  # S-Type
        header.setSectionResizeMode(7, QHeaderView.Stretch)           # Description
        header.setSectionResizeMode(8, QHeaderView.ResizeToContents)  # Date
        
        layout.addWidget(self.table)
        
        # Connexion du signal
        self.table.cellClicked.connect(self.fill_fields)
        
        panel.setLayout(layout)
        return panel

    def load_data(self):
        """Charge les données avec calculs de statistiques"""
        try:
            self.table.setRowCount(0)
            self.cursor.execute("SELECT * FROM products ORDER BY id DESC")
            products = self.cursor.fetchall()
            
            total_value = 0
            
            for row_number, row_data in enumerate(products):
                self.table.insertRow(row_number)
                for column_number, data in enumerate(row_data):
                    item = QtWidgets.QTableWidgetItem(str(data))
                    item.setTextAlignment(Qt.AlignCenter if column_number in [0, 2, 3] else Qt.AlignLeft)
                    
                    # Formatage spécial pour le prix
                    if column_number == 2:
                        try:
                            price = float(data)
                            item.setText(f"{price:.2f} €")
                            quantity = int(row_data[3])
                            total_value += price * quantity
                        except (ValueError, TypeError):
                            pass
                    
                    # Couleur pour les quantités faibles
                    if column_number == 3:
                        try:
                            qty = int(data)
                            if qty < 10:
                                item.setForeground(QtGui.QColor("#F44336"))
                                item.setFont(QtGui.QFont("Arial", 10, QtGui.QFont.Bold))
                        except (ValueError, TypeError):
                            pass
                    
                    self.table.setItem(row_number, column_number, item)
            
            # Mise à jour des statistiques
            self.stats_label.setText(f"Total: {len(products)} produit{'s' if len(products) > 1 else ''}")
            self.value_label.setText(f"Valeur: {total_value:.2f} €")
            
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Erreur", f"Erreur lors du chargement des données:\n{err}")

    def filter_table(self):
        """Filtre la table en fonction du texte de recherche"""
        search_text = self.search_field.text().lower()
        
        for row in range(self.table.rowCount()):
            match = False
            for col in range(self.table.columnCount()):
                item = self.table.item(row, col)
                if item and search_text in item.text().lower():
                    match = True
                    break
            
            self.table.setRowHidden(row, not match)

    def add_product(self):
        name = self.name_field.text().strip()
        price = self.price_field.text().strip()
        quantity = self.quantity_field.value()
        season = self.season_field.currentText()
        type_ = self.type_field.currentText()
        sub_type = self.sub_type_field.text().strip()
        description = self.description_field.toPlainText().strip()

        if not name or not price:
            QMessageBox.warning(self, "⚠️ Champs manquants", 
                              "Veuillez remplir les champs obligatoires:\n• Nom du produit\n• Prix")
            return

        try:
            price_float = float(price.replace(',', '.'))
            if price_float < 0:
                raise ValueError("Le prix ne peut pas être négatif")
        except ValueError:
            QMessageBox.warning(self, "⚠️ Prix invalide", 
                              "Le prix doit être un nombre valide (ex: 19.99)")
            return

        try:
            sql = """INSERT INTO products 
                     (name, price, quantity, season, type, sub_type, description)
                     VALUES (%s, %s, %s, %s, %s, %s, %s)"""
            self.cursor.execute(sql, (name, price_float, quantity, season, type_, sub_type, description))
            self.conn.commit()
            self.load_data()
            self.clear_fields()
            QMessageBox.information(self, "✅ Succès", f"Produit '{name}' ajouté avec succès!")
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "❌ Erreur", f"Erreur lors de l'ajout:\n{err}")

    def update_product(self):
        prod_id = self.id_field.text()
        if not prod_id:
            QMessageBox.warning(self, "⚠️ Sélection manquante", 
                              "Veuillez sélectionner un produit dans la table pour le mettre à jour.")
            return

        name = self.name_field.text().strip()
        price = self.price_field.text().strip()
        quantity = self.quantity_field.value()
        season = self.season_field.currentText()
        type_ = self.type_field.currentText()
        sub_type = self.sub_type_field.text().strip()
        description = self.description_field.toPlainText().strip()

        if not name or not price:
            QMessageBox.warning(self, "⚠️ Champs manquants", 
                              "Veuillez remplir les champs obligatoires.")
            return

        try:
            price_float = float(price.replace(',', '.'))
            if price_float < 0:
                raise ValueError("Le prix ne peut pas être négatif")
        except ValueError:
            QMessageBox.warning(self, "⚠️ Prix invalide", 
                              "Le prix doit être un nombre valide (ex: 19.99)")
            return

        try:
            sql = """UPDATE products SET name=%s, price=%s, quantity=%s, season=%s, 
                     type=%s, sub_type=%s, description=%s WHERE id=%s"""
            self.cursor.execute(sql, (name, price_float, quantity, season, type_, sub_type, description, prod_id))
            self.conn.commit()
            self.load_data()
            self.clear_fields()
            QMessageBox.information(self, "✅ Succès", f"Produit ID {prod_id} mis à jour avec succès!")
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "❌ Erreur", f"Erreur lors de la mise à jour:\n{err}")

    def delete_product(self):
        prod_id = self.id_field.text()
        if not prod_id:
            QMessageBox.warning(self, "⚠️ Sélection manquante", 
                              "Veuillez sélectionner un produit dans la table pour le supprimer.")
            return

        name = self.name_field.text()
        price = self.price_field.text()
        
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Question)
        msg.setWindowTitle("🗑️ Confirmation de suppression")
        msg.setText(f"Êtes-vous sûr de vouloir supprimer le produit:")
        msg.setInformativeText(f"• ID: {prod_id}\n• Nom: {name}\n• Prix: {price}")
        msg.setDetailedText("Cette action est irréversible et supprimera définitivement ce produit de l'inventaire.")
        msg.setStandardButtons(QMessageBox.Yes | QMessageBox.Cancel)
        msg.setDefaultButton(QMessageBox.Cancel)
        
        reply = msg.exec_()
        
        if reply == QMessageBox.Yes:
            try:
                sql = "DELETE FROM products WHERE id=%s"
                self.cursor.execute(sql, (prod_id,))
                self.conn.commit()
                self.load_data()
                self.clear_fields()
                QMessageBox.information(self, "✅ Succès", f"Produit '{name}' supprimé avec succès!")
            except mysql.connector.Error as err:
                QMessageBox.critical(self, "❌ Erreur", f"Erreur lors de la suppression:\n{err}")

    def clear_fields(self):
        """Efface tous les champs du formulaire"""
        self.id_field.clear()
        self.name_field.clear()
        self.price_field.clear()
        self.quantity_field.setValue(0)
        self.season_field.setCurrentIndex(0)
        self.type_field.setCurrentIndex(0)
        self.sub_type_field.clear()
        self.description_field.clear()
        self.name_field.setFocus()


    def fill_fields(self, row, column):
        self.id_field.setText(self.table.item(row, 0).text())
        self.name_field.setText(self.table.item(row, 1).text())
        self.price_field.setText(self.table.item(row, 2).text())
        self.quantity_field.setValue(int(self.table.item(row, 3).text()))
        self.season_field.setCurrentText(self.table.item(row, 4).text())
        self.type_field.setCurrentText(self.table.item(row, 5).text())
        self.sub_type_field.setText(self.table.item(row, 6).text())
        self.description_field.setText(self.table.item(row, 7).text())

def main():
    app = QtWidgets.QApplication(sys.argv)
    window = ProductManager()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
