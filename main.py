import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QFont, QFontDatabase

from securebox_gui.ui.login_dialog import LoginDialog
from securebox_gui.ui.main_window import MainWindow

def main():
    app = QApplication(sys.argv)
    
    # Global Font Setup (Modern looking fallbacks)
    font_id = QFontDatabase.addApplicationFont(":/fonts/Inter-Regular.ttf") 
    # (Assuming we might add fonts later, for now we rely on system fonts)
    
    app_font = QFont("Segoe UI", 10)
    app_font.setStyleHint(QFont.StyleHint.SansSerif)
    app.setFont(app_font)

    # 1. Show Login Dialog
    login = LoginDialog()
    if login.exec() == LoginDialog.DialogCode.Accepted:
        # 2. Login Success -> Show Main Window
        window = MainWindow()
        window.show()
        sys.exit(app.exec())
    else:
        # Login cancelled or failed
        sys.exit(0)

if __name__ == '__main__':
    main()
