from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QColor, QPalette

class ThemeManager:
    """
    Manages application themes and styles.
    """
    
    THEMES = {
        "Dark Security": {
            "bg_main": "#1e1e2e",
            "bg_sidebar": "#181825",
            "bg_widget": "#313244",
            "fg_primary": "#cdd6f4",
            "fg_secondary": "#a6adc8",
            "accent": "#89b4fa",
            "accent_hover": "#b4befe",
            "error": "#f38ba8",
            "success": "#a6e3a1",
            "border": "#45475a",
            "font_main": "Segoe UI, Inter, sans-serif"
        },
        "Light Professional": {
            "bg_main": "#eff1f5",
            "bg_sidebar": "#e6e9ef",
            "bg_widget": "#ffffff",
            "fg_primary": "#4c4f69",
            "fg_secondary": "#5c5f77",
            "accent": "#1e66f5",
            "accent_hover": "#7287fd",
            "error": "#d20f39",
            "success": "#40a02b",
            "border": "#bcc0cc",
            "font_main": "Segoe UI, Inter, sans-serif"
        }
    }

    def __init__(self):
        self.current_theme_name = "Dark Security"

    def apply_theme(self, app: QApplication, theme_name: str = "Dark Security"):
        if theme_name not in self.THEMES:
            return
        
        self.current_theme_name = theme_name
        colors = self.THEMES[theme_name]
        
        # Generate QSS
        qss = f"""
        QMainWindow, QDialog {{
            background-color: {colors['bg_main']};
        }}
        QWidget {{
            font-family: '{colors['font_main']}';
            color: {colors['fg_primary']};
        }}
        QLabel {{
            color: {colors['fg_primary']};
        }}
        QLabel#subtitle, QLabel#user_info {{
            color: {colors['fg_secondary']};
        }}
        
        /* Sidebar */
        QFrame#sidebar {{
            background-color: {colors['bg_sidebar']};
            border-right: 1px solid {colors['border']};
        }}
        
        /* Buttons */
        QPushButton {{
            background-color: transparent;
            color: {colors['fg_secondary']};
            border-radius: 6px;
            padding: 8px 16px;
        }}
        QPushButton:hover {{
            background-color: {colors['bg_widget']};
            color: {colors['fg_primary']};
        }}
        QPushButton:checked, QPushButton#active_nav {{
            background-color: {colors['bg_widget']};
            color: {colors['accent']};
            border-left: 3px solid {colors['accent']};
        }}
        QPushButton#primary_btn {{
            background-color: {colors['accent']};
            color: {colors['bg_main']};
            font-weight: bold;
        }}
        QPushButton#primary_btn:hover {{
            background-color: {colors['accent_hover']};
        }}
        
        /* Inputs */
        QLineEdit, QTextEdit, QPlainTextEdit {{
            background-color: {colors['bg_widget']};
            border: 1px solid {colors['border']};
            border-radius: 4px;
            color: {colors['fg_primary']};
            padding: 6px;
        }}
        QLineEdit:focus, QTextEdit:focus {{
            border: 1px solid {colors['accent']};
        }}
        
        /* Scrollbars */
        QScrollBar:vertical {{
            border: none;
            background: {colors['bg_main']};
            width: 8px;
            margin: 0px 0px 0px 0px;
        }}
        QScrollBar::handle:vertical {{
            background: {colors['border']};
            min-height: 20px;
            border-radius: 4px;
        }}
        """
        
        app.setStyleSheet(qss)

# Global singleton
theme_manager = ThemeManager()
