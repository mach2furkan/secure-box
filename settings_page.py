from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTabWidget, QLabel, 
                               QComboBox, QCheckBox, QPushButton, QSlider, QFormLayout)
from PySide6.QtCore import Qt

from securebox_gui.ui.theme_manager import theme_manager
from PySide6.QtWidgets import QApplication

class SettingsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)

        title = QLabel("Settings")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #cdd6f4; margin-bottom: 20px;")
        layout.addWidget(title)

        tabs = QTabWidget()
        tabs.setStyleSheet("""
            QTabWidget::pane { border: 1px solid #45475a; border-radius: 4px; }
            QTabBar::tab { background: #313244; color: #a6adc8; padding: 10px 20px; border-top-left-radius: 4px; border-top-right-radius: 4px; margin-right: 2px; }
            QTabBar::tab:selected { background: #45475a; color: #cdd6f4; font-weight: bold; }
        """)
        
        tabs.addTab(self.create_general_tab(), "General")
        tabs.addTab(self.create_appearance_tab(), "Appearance")
        tabs.addTab(self.create_security_tab(), "Security")
        
        layout.addWidget(tabs)
        
        # Version Info
        lbl_version = QLabel("SecureBox v1.0.0-alpha")
        lbl_version.setAlignment(Qt.AlignmentFlag.AlignRight)
        lbl_version.setStyleSheet("color: #585b70; margin-top: 10px;")
        layout.addWidget(lbl_version)

    def create_general_tab(self):
        widget = QWidget()
        layout = QFormLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Profile
        combo_profile = QComboBox()
        combo_profile.addItems(["Default Vault", "Work Vault", "Personal (Offline)"])
        layout.addRow("Active Profile:", combo_profile)
        
        # Language
        combo_lang = QComboBox()
        combo_lang.addItems(["English", "Turkish", "German"])
        layout.addRow("Language:", combo_lang)
        
        return widget

    def create_appearance_tab(self):
        widget = QWidget()
        layout = QFormLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Theme
        self.combo_theme = QComboBox()
        self.combo_theme.addItems(list(theme_manager.THEMES.keys()))
        self.combo_theme.currentTextChanged.connect(self.change_theme)
        layout.addRow("UI Theme:", self.combo_theme)
        
        # Font Size
        slider_font = QSlider(Qt.Orientation.Horizontal)
        slider_font.setRange(10, 16)
        slider_font.setValue(12)
        layout.addRow("Font Size:", slider_font)
        
        return widget

    def create_security_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        check_autolock = QCheckBox("Enable Auto-Lock when inactive")
        check_autolock.setChecked(True)
        layout.addWidget(check_autolock)
        
        check_clipboard = QCheckBox("Clear Clipboard after 60 seconds")
        check_clipboard.setChecked(True)
        layout.addWidget(check_clipboard)
        
        layout.addSpacing(20)
        
        lbl_advanced = QLabel("Advanced Encryption Parameters")
        lbl_advanced.setStyleSheet("font-weight: bold; color: #f38ba8;")
        layout.addWidget(lbl_advanced)
        
        btn_rekey = QPushButton("Rotate Master Key")
        btn_rekey.setFixedWidth(200)
        btn_rekey.setStyleSheet("background-color: #f38ba8; color: #1e1e2e;")
        layout.addWidget(btn_rekey)
        
        layout.addStretch()
        return widget

    def change_theme(self, theme_name):
        theme_manager.apply_theme(QApplication.instance(), theme_name)
