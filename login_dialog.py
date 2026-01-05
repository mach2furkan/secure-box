from PySide6.QtWidgets import (QDialog, QVBoxLayout, QLabel, QLineEdit, 
                               QPushButton, QMessageBox, QProgressBar)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont

from securebox_gui.core.backend import backend

class LoginDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SecureBox - Unlock Vault")
        self.setFixedSize(400, 300)
        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.FramelessWindowHint)
        self.setStyleSheet("""
            QDialog {
                background-color: #1e1e2e;
                border: 1px solid #333;
                border-radius: 10px;
            }
            QLabel {
                color: #cdd6f4;
                font-family: 'Segoe UI', sans-serif;
            }
            QLineEdit {
                background-color: #313244;
                color: #cdd6f4;
                border: 1px solid #45475a;
                border-radius: 5px;
                padding: 8px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 1px solid #89b4fa;
            }
            QPushButton {
                background-color: #89b4fa;
                color: #1e1e2e;
                border: none;
                border-radius: 5px;
                padding: 10px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #b4befe;
            }
            QPushButton:pressed {
                background-color: #74c7ec;
            }
            QProgressBar {
                border: 1px solid #45475a;
                border-radius: 5px;
                text-align: center;
                color: #cdd6f4;
            }
            QProgressBar::chunk {
                background-color: #f38ba8;
            }
        """)

        self.failed_attempts = 0
        self.lockout_duration = 5  # seconds
        
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)

        # Logo / Title
        title_label = QLabel("SecureBox")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        font = QFont("Segoe UI", 24, QFont.Weight.Bold)
        title_label.setFont(font)
        title_label.setStyleSheet("color: #89b4fa;")
        layout.addWidget(title_label)
        
        subtitle = QLabel("Enter Master Password to Unlock")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #a6adc8; font-size: 12px;")
        layout.addWidget(subtitle)

        # Password Input
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Master Password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.returnPressed.connect(self.attempt_login)
        layout.addWidget(self.password_input)

        # Unlock Button
        self.unlock_btn = QPushButton("Unlock Vault")
        self.unlock_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.unlock_btn.clicked.connect(self.attempt_login)
        layout.addWidget(self.unlock_btn)
        
        # Feedback Label
        self.feedback_label = QLabel("")
        self.feedback_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.feedback_label.setStyleSheet("color: #f38ba8; font-size: 12px;")
        layout.addWidget(self.feedback_label)

        # Create New Vault Link
        self.create_link = QLabel('<a href="#" style="color: #94e2d5; text-decoration: none;">Create New Vault</a>')
        self.create_link.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.create_link.setOpenExternalLinks(False)
        self.create_link.linkActivated.connect(self.create_vault_dummy)
        layout.addWidget(self.create_link)

        self.setLayout(layout)

    def attempt_login(self):
        password = self.password_input.text()
        
        if not password:
            self.feedback_label.setText("Password cannot be empty.")
            return

        self.unlock_btn.setEnabled(False)
        self.unlock_btn.setText("Verifying...")
        self.feedback_label.setText("")
        QApplication.processEvents()

        if backend.unlock_vault(password):
            self.accept()
        else:
            self.failed_attempts += 1
            self.unlock_btn.setEnabled(True)
            self.unlock_btn.setText("Unlock Vault")
            self.password_input.clear()
            self.password_input.setFocus()
            
            if self.failed_attempts >= 3:
                self.start_lockout()
            else:
                self.feedback_label.setText(f"Wrong password. ({self.failed_attempts}/3)")

    def start_lockout(self):
        self.feedback_label.setText(f"Too many attempts. Locked for {self.lockout_duration}s.")
        self.password_input.setEnabled(False)
        self.unlock_btn.setEnabled(False)
        
        self.timer_counter = self.lockout_duration
        self.lockout_timer = QTimer(self)
        self.lockout_timer.timeout.connect(self.update_lockout_timer)
        self.lockout_timer.start(1000)

    def update_lockout_timer(self):
        self.timer_counter -= 1
        if self.timer_counter <= 0:
            self.lockout_timer.stop()
            self.end_lockout()
        else:
             self.feedback_label.setText(f"Too many attempts. Locked for {self.timer_counter}s.")

    def end_lockout(self):
        self.failed_attempts = 0
        self.password_input.setEnabled(True)
        self.unlock_btn.setEnabled(True)
        self.feedback_label.setText("Please try again.")
        self.password_input.setFocus()

    def create_vault_dummy(self):
        QMessageBox.information(self, "Create Vault", "Feature coming soon: New Vault Wizard")

from PySide6.QtWidgets import QApplication
