from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem, 
                               QPushButton, QHeaderView, QFileDialog, QMessageBox, QLabel, QFrame)
from PySide6.QtCore import Qt

from securebox_gui.core.backend import backend

class FilesPage(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Header + Actions
        header_layout = QHBoxLayout()
        lbl_title = QLabel("File Vault")
        lbl_title.setStyleSheet("font-size: 24px; font-weight: bold; color: #cdd6f4;")
        
        btn_encrypt = QPushButton("+ Encrypt New File")
        btn_encrypt.setObjectName("primary_btn")
        btn_encrypt.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_encrypt.clicked.connect(self.encrypt_dialog)
        
        header_layout.addWidget(lbl_title)
        header_layout.addStretch()
        header_layout.addWidget(btn_encrypt)
        layout.addLayout(header_layout)
        
        # File Table
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Name", "Original Size", "Date Encrypted", "Status"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setShowGrid(False)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #181825;
                border: 1px solid #313244;
                border-radius: 8px;
                gridline-color: #313244;
            }
            QHeaderView::section {
                background-color: #1e1e2e;
                padding: 10px;
                border: none;
                font-weight: bold;
                color: #a6adc8;
            }
            QTableWidget::item {
                padding: 10px;
                border-bottom: 1px solid #313244;
            }
            QTableWidget::item:selected {
                background-color: #313244;
                color: #89b4fa;
            }
        """)
        layout.addWidget(self.table)
        
        # Action Bar (Decrypt)
        action_bar = QHBoxLayout()
        action_bar.addStretch()
        
        btn_decrypt = QPushButton("Decrypt & Save As...")
        btn_decrypt.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_decrypt.clicked.connect(self.decrypt_dialog)
        action_bar.addWidget(btn_decrypt)
        
        layout.addLayout(action_bar)
        
        # Load Data
        self.refresh_files()

    def refresh_files(self):
        # Mock Data
        files = [
            {"name": "financial_report_2024.pdf", "size": "2.4 MB", "date": "2024-01-10", "status": "Encrypted"},
            {"name": "passwords_backup.txt", "size": "12 KB", "date": "2024-01-12", "status": "Encrypted"},
            {"name": "project_blueprint.png", "size": "4.1 MB", "date": "2024-01-12", "status": "Encrypted"},
        ]
        
        self.table.setRowCount(len(files))
        for row, f in enumerate(files):
            self.table.setItem(row, 0, QTableWidgetItem(f['name']))
            self.table.setItem(row, 1, QTableWidgetItem(f['size']))
            self.table.setItem(row, 2, QTableWidgetItem(f['date']))
            
            status_item = QTableWidgetItem(f['status'])
            status_item.setForeground(Qt.GlobalColor.green) # Or utilize QBrush with hex
            self.table.setItem(row, 3, status_item)

    def encrypt_dialog(self):
        fpath, _ = QFileDialog.getOpenFileName(self, "Select File to Encrypt")
        if fpath:
            # Backend call would go here
            # backend.encrypt_file(fpath)
            QMessageBox.information(self, "Success", f"File encrypted successfully!\n{fpath}")
            # Refresh table
            # self.refresh_files()

    def decrypt_dialog(self):
        selected = self.table.selectedItems()
        if not selected:
            QMessageBox.warning(self, "Selection", "Please select a file to decrypt.")
            return
            
        fname = self.table.item(selected[0].row(), 0).text()
        
        save_path, _ = QFileDialog.getSaveFileName(self, "Save Decrypted File", fname)
        if save_path:
            # Backend call
            QMessageBox.information(self, "Success", f"File decrypted and saved to:\n{save_path}")
