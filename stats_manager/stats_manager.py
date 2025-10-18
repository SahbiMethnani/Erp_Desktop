import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import mysql.connector
from datetime import datetime
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class StatsWindow(QtWidgets.QWidget):
    """Module simplifié pour analytics dashboard importable en un seul fichier"""
    def __init__(self, db_config=None):
        super().__init__()
        self.db_config = db_config or {
            'host':'','user':'','password':'','database':''
        }
        self.setWindowTitle('ERP Analytics Dashboard')
        self.resize(900, 650)
        self.setWindowIcon(QtGui.QIcon.fromTheme("view-statistics"))  # Si icône système dispo
        self._connect_db()
        self._build_ui()
        self._apply_styles()
        self.load_stats()

    def _connect_db(self):
        try:
            self.conn = mysql.connector.connect(**self.db_config)
            self.cursor = self.conn.cursor()
        except mysql.connector.Error as e:
            QtWidgets.QMessageBox.critical(self, 'DB Error', str(e))
            sys.exit(1)

    def _build_ui(self):
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(15)

        # Controls Layout
        ctrl_layout = QtWidgets.QHBoxLayout()
        ctrl_layout.setSpacing(10)

        self.month_combo = QtWidgets.QComboBox()
        font_combo = self.month_combo.font()
        font_combo.setPointSize(11)
        self.month_combo.setFont(font_combo)
        month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                       'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        year = datetime.now().year
        for i, name in enumerate(month_names, 1):
            self.month_combo.addItem(f"{name} {year}", (i, year))
        ctrl_layout.addWidget(QtWidgets.QLabel("Select Month:"))
        ctrl_layout.addWidget(self.month_combo)

        btn_refresh = QtWidgets.QPushButton('Refresh')
        btn_refresh.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        btn_refresh.clicked.connect(self.load_stats)
        ctrl_layout.addWidget(btn_refresh)

        ctrl_layout.addStretch()
        main_layout.addLayout(ctrl_layout)

        # Charts Layout - horizontal
        charts_layout = QtWidgets.QHBoxLayout()
        charts_layout.setSpacing(20)

        # Bar chart
        self.fig_bar = Figure(dpi=100)
        self.canvas_bar = FigureCanvas(self.fig_bar)
        self.canvas_bar.setMinimumWidth(400)
        charts_layout.addWidget(self.canvas_bar, 2)

        # Pie chart
        self.fig_pie = Figure(dpi=100)
        self.canvas_pie = FigureCanvas(self.fig_pie)
        self.canvas_pie.setMinimumWidth(400)
        charts_layout.addWidget(self.canvas_pie, 1)

        main_layout.addLayout(charts_layout)

    def _apply_styles(self):
        # Application style sheet - light and modern
        style = """
        QWidget {
            background-color: #f9fafc;
            color: #2b2b2b;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        QLabel {
            font-weight: 600;
            font-size: 13px;
        }
        QComboBox {
            padding: 6px 12px;
            border: 1.5px solid #a6a9af;
            border-radius: 6px;
            font-size: 13px;
            min-width: 120px;
        }
        QComboBox:hover {
            border-color: #4a90e2;
        }
        QPushButton {
            background-color: #4a90e2;
            color: white;
            border-radius: 8px;
            padding: 8px 16px;
            font-weight: 600;
            font-size: 14px;
            min-width: 100px;
            border: none;
            transition: background-color 0.2s ease;
        }
        QPushButton:hover {
            background-color: #357ABD;
        }
        QPushButton:pressed {
            background-color: #2c5da1;
        }
        """
        self.setStyleSheet(style)

    def load_stats(self):
        month, year = self.month_combo.currentData()
        # Employee sales
        q1 = '''SELECT CONCAT(e.name,' ',e.last_name), SUM(s.num_products)
                FROM sales s JOIN employees e ON s.employee_id=e.id
                WHERE MONTH(s.sale_date)=%s AND YEAR(s.sale_date)=%s
                GROUP BY e.id'''        
        self.cursor.execute(q1, (month, year))
        data_emp = self.cursor.fetchall()
        names = [r[0] for r in data_emp]
        vals  = [r[1] for r in data_emp]

        ax1 = self.fig_bar.clear() or self.fig_bar.add_subplot(111)
        ax1.bar(names, vals, color='#4a90e2', edgecolor='black', alpha=0.85)
        ax1.set_title('Employee Sales', fontsize=14, fontweight='bold')
        ax1.tick_params(axis='x', rotation=45, labelsize=11)
        ax1.tick_params(axis='y', labelsize=11)
        self.fig_bar.tight_layout()
        self.canvas_bar.draw()

        # Product distribution
        q2 = '''SELECT p.name, SUM(s.num_products)
                FROM sales s JOIN products p ON s.product_id=p.id
                WHERE MONTH(s.sale_date)=%s AND YEAR(s.sale_date)=%s
                GROUP BY p.id'''        
        self.cursor.execute(q2, (month, year))
        data_prod = self.cursor.fetchall()
        labels = [r[0] for r in data_prod]
        sizes  = [r[1] for r in data_prod]

        ax2 = self.fig_pie.clear() or self.fig_pie.add_subplot(111)
        colors = ['#4a90e2', '#50e3c2', '#f5a623', '#d0021b', '#9013fe', '#b8e986']
        ax2.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors[:len(labels)], textprops={'fontsize':11})
        ax2.set_title('Product Distribution', fontsize=14, fontweight='bold')
        self.fig_pie.tight_layout()
        self.canvas_pie.draw()
    def employee_of_month(self):
        q4="""SELECT name, last_name, position
FROM employees
WHERE id = (
    SELECT employee_id
    FROM sales
    ORDER BY num_products DESC
    LIMIT 1
);
"""    
        self.employee=self.cursor.fetchone()
        
     

    def closeEvent(self, event):
        if hasattr(self, 'conn') and self.conn.is_connected():
            self.cursor.close()
            self.conn.close()
        super().closeEvent(event)
  
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    app.setStyle('Fusion')  # Look moderne et homogène sur tous les OS
    win = StatsWindow()
    win.show()
    sys.exit(app.exec_())
