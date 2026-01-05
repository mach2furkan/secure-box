from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                               QPushButton, QStackedWidget, QLabel, QFrame, QLineEdit, QApplication)
from PySide6.QtCore import Qt, QSize, QTimer, QEvent
from PySide6.QtGui import QIcon, QAction

from securebox_gui.core.backend import backend
from securebox_gui.ui.theme_manager import theme_manager
from securebox_gui.ui.widgets.toast import Toast

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SecureBox")
        self.resize(1200, 800)
        
        # Auto-lock Setup
        self.inactivity_timer = QTimer(self)
        self.inactivity_limit = 300000  # 5 minutes (initially)
        self.inactivity_timer.timeout.connect(self.lock_app)
        self.inactivity_timer.start(self.inactivity_limit)
        
        self.init_ui()
        
        # Apply Theme (this will style the window)
        theme_manager.apply_theme(QApplication.instance())

        # Install event filter for auto-lock
        QApplication.instance().installEventFilter(self)

    def init_ui(self):
        # Central Widget & Main Layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # --- Sidebar ---
        self.sidebar = QFrame()
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setFixedWidth(260)
        
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(10, 20, 10, 20)
        sidebar_layout.setSpacing(8)

        # Sidebar Header
        self.lbl_app_title = QLabel("SecureBox \N{LOCK}")
        self.lbl_app_title.setStyleSheet("font-size: 22px; font-weight: bold; color: #89b4fa; margin-bottom: 20px;")
        self.lbl_app_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sidebar_layout.addWidget(self.lbl_app_title)

        # Navigation
        self.nav_btns = []
        self.btn_dashboard = self.add_nav_btn("Dashboard", sidebar_layout)
        self.btn_notes = self.add_nav_btn("Vault Notes", sidebar_layout)
        self.btn_messages = self.add_nav_btn("Messages", sidebar_layout)
        self.btn_files = self.add_nav_btn("File Encryption", sidebar_layout)
        
        sidebar_layout.addStretch()
        
        self.btn_settings = self.add_nav_btn("Settings", sidebar_layout)
        
        # User Info
        self.lbl_user_info = QLabel(f"{backend.get_current_user()}")
        self.lbl_user_info.setObjectName("user_info")
        self.lbl_user_info.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sidebar_layout.addWidget(self.lbl_user_info)

        main_layout.addWidget(self.sidebar)

        # --- Right Content Area ---
        content_frame = QFrame()
        # content_frame.setStyleSheet("background-color: #1e1e2e;") # Handled by theme
        right_layout = QVBoxLayout(content_frame)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(0)

        # Top Bar (Search + Utils)
        top_bar = QFrame()
        top_bar.setFixedHeight(60)
        top_bar.setStyleSheet("border-bottom: 1px solid #313244; background-color: #1e1e2e;")
        top_bar_layout = QHBoxLayout(top_bar)
        top_bar_layout.setContentsMargins(20, 0, 20, 0)

        # Global Search
        self.search_bar = QLineEdit()
        self.search_bar.setPlaceholderText("Search notes, messages, files...")
        self.search_bar.setFixedWidth(400)
        self.search_bar.setStyleSheet("""
            QLineEdit {
                border-radius: 18px;
                padding-left: 15px;
                background-color: #181825;
                border: 1px solid #313244;
            }
            QLineEdit:focus {
                border: 1px solid #89b4fa;
            }
        """)
        top_bar_layout.addWidget(self.search_bar)
        
        top_bar_layout.addStretch()

        # Quick Actions (Lock, etc)
        btn_lock = QPushButton("Lock")
        btn_lock.setFixedWidth(80)
        btn_lock.setStyleSheet("background-color: #f38ba8; color: #1e1e2e; font-weight: bold;")
        btn_lock.clicked.connect(self.lock_app)
        top_bar_layout.addWidget(btn_lock)

        right_layout.addWidget(top_bar)

        # Stacked Pages
        self.pages = QStackedWidget()
        right_layout.addWidget(self.pages)
        
        # Init Real Pages
        from securebox_gui.ui.dashboard_page import DashboardPage
        from securebox_gui.ui.notes_page import NotesPage
        from securebox_gui.ui.messages_page import MessagesPage
        from securebox_gui.ui.files_page import FilesPage
        from securebox_gui.ui.settings_page import SettingsPage
        
        self.page_dashboard = DashboardPage()
        self.page_notes = NotesPage()
        self.page_messages = MessagesPage()
        self.page_files = FilesPage()
        self.page_settings = SettingsPage()

        self.pages.addWidget(self.page_dashboard)
        self.pages.addWidget(self.page_notes)
        self.pages.addWidget(self.page_messages)
        self.pages.addWidget(self.page_files)
        self.pages.addWidget(self.page_settings)

        main_layout.addWidget(content_frame)

        # Connect Navigation
        self.btn_dashboard.clicked.connect(lambda: self.switch_page(0, self.btn_dashboard))
        self.btn_notes.clicked.connect(lambda: self.switch_page(1, self.btn_notes))
        self.btn_messages.clicked.connect(lambda: self.switch_page(2, self.btn_messages))
        self.btn_files.clicked.connect(lambda: self.switch_page(3, self.btn_files))
        self.btn_settings.clicked.connect(lambda: self.switch_page(4, self.btn_settings))

        # Initial Page
        self.btn_dashboard.click()

    def add_nav_btn(self, text, layout):
        btn = QPushButton(text)
        btn.setCheckable(True)
        btn.setAutoExclusive(True)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        layout.addWidget(btn)
        self.nav_btns.append(btn)
        return btn

    def create_dummy_page(self, title):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label = QLabel(title)
        label.setStyleSheet("color: #45475a; font-size: 24px; font-weight: bold;")
        layout.addWidget(label)
        return page

    def switch_page(self, index, btn):
        self.pages.setCurrentIndex(index)
        btn.setChecked(True)
        # Handle "active" styling logic in QSS or here if needed

    def lock_app(self):
        # In a real app, this would hide the main window and show the LoginDialog again
        # For now, we'll just simulate by closing (or we could show an overlay)
        # Let's show a Toast instead of exiting for this demo
        self.show_toast("App would lock now (Simulation)", "info")
        # Real logic: self.close(), open login dialog loop in main.py

    def show_toast(self, message, style="info"):
        toast = Toast(self, message, style=style)
        toast.show_toast()

    def eventFilter(self, source, event):
        # Reset auto-lock timer on user activity
        if event.type() in (QEvent.Type.MouseMove, QEvent.Type.KeyPress, QEvent.Type.MouseButtonPress):
            self.inactivity_timer.start(self.inactivity_limit)
        return super().eventFilter(source, event)
    
    def resizeEvent(self, event):
        # Responsive Sidebar Logic
        if event.size().width() < 900:
            self.sidebar.setFixedWidth(70)
            self.lbl_app_title.setText("\N{LOCK}")
            self.lbl_user_info.hide()
            for btn in self.nav_btns:
                # Store original text if not stored
                if not hasattr(btn, 'original_text'):
                    btn.original_text = btn.text()
                # Use simplified text or icon (simulated here with first letter)
                btn.setText(btn.original_text[0])
        else:
            self.sidebar.setFixedWidth(260)
            self.lbl_app_title.setText("SecureBox \N{LOCK}")
            self.lbl_user_info.show()
            for btn in self.nav_btns:
                if hasattr(btn, 'original_text'):
                    btn.setText(btn.original_text)
        
        super().resizeEvent(event)
