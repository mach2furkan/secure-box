from PySide6.QtWidgets import (QWidget, QHBoxLayout, QVBoxLayout, QListWidget, QListWidgetItem,
                               QLineEdit, QPushButton, QLabel, QFrame, QScrollArea)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QColor, QPainter, QBrush, QFontMetrics

from securebox_gui.core.backend import backend

class MessageBubble(QWidget):
    """
    A WhatsApp-style message bubble.
    """
    def __init__(self, content, is_me=False, timestamp="Now"):
        super().__init__()
        self._content = content
        self._is_me = is_me
        self.setContentsMargins(0, 5, 0, 5)
        
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Spacer on one side
        if is_me:
            main_layout.addStretch()

        # Bubble
        self.bubble = QLabel(content)
        self.bubble.setWordWrap(True)
        self.bubble.setMaximumWidth(400)
        
        color = "#89b4fa" if is_me else "#313244"
        text_col = "#1e1e2e" if is_me else "#cdd6f4"
        
        self.bubble.setStyleSheet(f"""
            QLabel {{
                background-color: {color};
                color: {text_col};
                border-radius: 12px;
                padding: 10px 15px;
                font-size: 14px;
            }}
        """)
        
        main_layout.addWidget(self.bubble)
        
        # Spacer on the other side
        if not is_me:
            main_layout.addStretch()

class MessagesPage(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.active_peer = None

    def init_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # -- Sidebar: Contacts --
        contact_panel = QWidget()
        contact_panel.setFixedWidth(250)
        contact_layout = QVBoxLayout(contact_panel)
        contact_layout.setContentsMargins(0, 0, 0, 0)
        
        lbl_contacts = QLabel("Messages")
        lbl_contacts.setStyleSheet("font-size: 18px; font-weight: bold; margin-bottom: 10px;")
        contact_layout.addWidget(lbl_contacts)
        
        self.contact_list = QListWidget()
        self.contact_list.setStyleSheet("""
            QListWidget { background-color: #181825; border-radius: 8px; border: 1px solid #313244; }
            QListWidget::item { padding: 12px; color: #cdd6f4; border-bottom: 1px solid #313244; }
            QListWidget::item:selected { background-color: #313244; border-left: 2px solid #89b4fa; }
        """)
        # Mock contacts
        self.contact_list.addItem("Alice (Secure)")
        self.contact_list.addItem("Bob (Team Lead)")
        self.contact_list.currentRowChanged.connect(self.select_contact)
        
        contact_layout.addWidget(self.contact_list)
        layout.addWidget(contact_panel)

        # -- Main: Chat View --
        chat_panel = QWidget()
        chat_layout = QVBoxLayout(chat_panel)
        chat_layout.setContentsMargins(20, 0, 0, 0)
        
        # Header
        self.lbl_chat_header = QLabel("Select a contact to start secure chat")
        self.lbl_chat_header.setStyleSheet("font-size: 16px; font-weight: bold; border-bottom: 1px solid #313244; padding-bottom: 10px;")
        chat_layout.addWidget(self.lbl_chat_header)
        
        # Messages Area
        self.msg_area = QScrollArea()
        self.msg_area.setWidgetResizable(True)
        self.msg_area.setStyleSheet("background: transparent; border: none;")
        
        self.msg_container = QWidget()
        self.msg_layout = QVBoxLayout(self.msg_container)
        self.msg_layout.addStretch() # Push messages to bottom
        
        self.msg_area.setWidget(self.msg_container)
        chat_layout.addWidget(self.msg_area)
        
        # Input Area
        input_box = QFrame()
        input_box.setStyleSheet("background-color: #313244; border-radius: 20px;")
        input_layout = QHBoxLayout(input_box)
        input_layout.setContentsMargins(10, 5, 10, 5)
        
        self.txt_input = QLineEdit()
        self.txt_input.setPlaceholderText("Type a secure message...")
        self.txt_input.setStyleSheet("background: transparent; border: none; font-size: 14px;")
        self.txt_input.returnPressed.connect(self.send_message)
        
        btn_send = QPushButton("\N{BLACK RIGHT-POINTING POINTER}")
        btn_send.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_send.setFixedSize(32, 32)
        btn_send.setStyleSheet("background-color: #89b4fa; color: #1e1e2e; border-radius: 16px; font-weight: bold;")
        btn_send.clicked.connect(self.send_message)

        input_layout.addWidget(self.txt_input)
        input_layout.addWidget(btn_send)
        
        chat_layout.addWidget(input_box)
        layout.addWidget(chat_panel)
        
    def select_contact(self, index):
        item = self.contact_list.currentItem()
        if not item: return
        
        name = item.text()
        self.active_peer = name
        self.lbl_chat_header.setText(f"Chat with {name} \N{LOCK}")
        
        # Clear mock messages
        self.clear_chat()
        
        # Add a dummy welcome message
        self.add_bubble(f"Secure channel established with {name}.", False)

    def clear_chat(self):
        # Remove all widgets from layout except the stretch
        while self.msg_layout.count() > 1:
            item = self.msg_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

    def send_message(self):
        text = self.txt_input.text().strip()
        if not text: return
        
        if not self.active_peer:
            # TODO: Show error toast
            return
            
        # UI Update
        self.add_bubble(text, True)
        self.txt_input.clear()
        
        # Backend Call (Simulated)
        backend.send_message(self.active_peer, text)
        
        # Verify receipt (Simulated reply)
        # In real code, this would be async via signals
        # self.add_bubble("Received.", False)

    def add_bubble(self, text, is_me):
        bubble = MessageBubble(text, is_me)
        # Insert before the stretch (which is the last item)
        self.msg_layout.insertWidget(self.msg_layout.count() - 1, bubble)
        
        # Scroll to bottom
        QTimer.singleShot(10, lambda: self.msg_area.verticalScrollBar().setValue(
            self.msg_area.verticalScrollBar().maximum()
        ))
        
from PySide6.QtCore import QTimer
