from PySide6.QtWidgets import QWidget, QGridLayout, QLabel, QVBoxLayout, QPushButton, QScrollArea
from PySide6.QtCore import Qt

from securebox_gui.ui.widgets.dashboard_card import DashboardCard
from securebox_gui.core.backend import backend

class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(20)

        # Title
        header = QLabel("Dashboard")
        header.setStyleSheet("font-size: 28px; font-weight: bold; color: #cdd6f4;")
        main_layout.addWidget(header)

        # Scroll Area for responsive grid
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("background: transparent; border: none;")
        
        content_widget = QWidget()
        scroll.setWidget(content_widget)
        
        grid = QGridLayout(content_widget)
        grid.setSpacing(20)
        
        # --- Card 1: Security Status ---
        status_layout = QVBoxLayout()
        status_info = backend.get_security_status()
        
        lbl_status = QLabel(f"Status: {status_info['status']}")
        lbl_status.setStyleSheet("color: #a6e3a1; font-size: 16px; font-weight: bold;")
        status_layout.addWidget(lbl_status)
        
        lbl_algo = QLabel(f"Algorithms: {status_info['algorithms']}")
        lbl_algo.setStyleSheet("color: #a6adc8; font-size: 13px;")
        status_layout.addWidget(lbl_algo)
        
        status_msg = QWidget()
        status_msg.setLayout(status_layout)
        
        card_security = DashboardCard("Security Center", status_msg, color_accent="#a6e3a1")
        grid.addWidget(card_security, 0, 0)
        
        # --- Card 2: Recent Messages ---
        msgs_layout = QVBoxLayout()
        lbl_msg = QLabel("No new encrypted messages.")
        lbl_msg.setStyleSheet("color: #bac2de; font-style: italic;")
        msgs_layout.addWidget(lbl_msg)
        
        msgs_widget = QWidget()
        msgs_widget.setLayout(msgs_layout)
        
        card_msgs = DashboardCard("Recent Messages", msgs_widget, color_accent="#89b4fa")
        grid.addWidget(card_msgs, 0, 1)

        # --- Card 3: Recent Notes ---
        notes_layout = QVBoxLayout()
        lbl_note = QLabel("• Project Alpha Keys\n• Meeting Notes\n• Backup Codes")
        lbl_note.setStyleSheet("color: #bac2de; line-height: 150%;")
        notes_layout.addWidget(lbl_note)
        
        notes_widget = QWidget()
        notes_widget.setLayout(notes_layout)
        
        card_notes = DashboardCard("Vault Notes", notes_widget, color_accent="#f9e2af")
        grid.addWidget(card_notes, 1, 0)
        
        # --- Card 4: Quick Actions ---
        actions_layout = QVBoxLayout()
        btn_new_note = QPushButton("+ New Note")
        btn_new_note.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_encrypt = QPushButton("\N{LOCK} Encrypt File")
        btn_encrypt.setCursor(Qt.CursorShape.PointingHandCursor)
        
        actions_layout.addWidget(btn_new_note)
        actions_layout.addWidget(btn_encrypt)
        
        actions_widget = QWidget()
        actions_widget.setLayout(actions_layout)
        
        card_actions = DashboardCard("Quick Actions", actions_widget, color_accent="#f38ba8")
        grid.addWidget(card_actions, 1, 1)

        # Push everything up
        grid.setRowStretch(2, 1)
        
        main_layout.addWidget(scroll)
