from PySide6.QtWidgets import (QWidget, QHBoxLayout, QVBoxLayout, QListWidget, 
                               QPlainTextEdit, QLabel, QPushButton, QLineEdit)
from PySide6.QtCore import Qt

from securebox_gui.core.backend import backend

class NotesPage(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.load_notes()

    def init_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)

        # --- Left Panel: Notes List ---
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(0, 0, 0, 0)
        
        lbl_list = QLabel("My Notes")
        lbl_list.setStyleSheet("font-size: 18px; font-weight: bold; color: #cdd6f4;")
        left_layout.addWidget(lbl_list)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Filter notes...")
        self.search_input.setStyleSheet("border-radius: 15px; padding-left: 10px;")
        left_layout.addWidget(self.search_input)

        self.notes_list = QListWidget()
        self.notes_list.setStyleSheet("""
            QListWidget {
                background-color: #181825;
                border: 1px solid #313244;
                border-radius: 8px;
            }
            QListWidget::item {
                padding: 10px;
                color: #cdd6f4;
                border-bottom: 1px solid #313244;
            }
            QListWidget::item:selected {
                background-color: #313244;
                color: #89b4fa;
                border-left: 3px solid #89b4fa;
            }
        """)
        self.notes_list.currentRowChanged.connect(self.display_note)
        left_layout.addWidget(self.notes_list)
        
        btn_new = QPushButton("+ New Note")
        btn_new.setObjectName("primary_btn")
        btn_new.clicked.connect(self.new_note)
        left_layout.addWidget(btn_new)

        layout.addWidget(left_panel, 1) # Stretch 1

        # --- Right Panel: Editor ---
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(0, 0, 0, 0)
        
        self.title_edit = QLineEdit()
        self.title_edit.setPlaceholderText("Note Title")
        self.title_edit.setStyleSheet("""
            font-size: 20px; 
            font-weight: bold; 
            background: transparent; 
            border: none; 
            border-bottom: 2px solid #313244;
        """)
        right_layout.addWidget(self.title_edit)
        
        self.content_edit = QPlainTextEdit()
        self.content_edit.setPlaceholderText("Start typing your secure note...")
        self.content_edit.setStyleSheet("""
            QPlainTextEdit {
                background-color: #1e1e2e;
                border: none;
                font-size: 14px;
                line-height: 1.5;
            }
        """)
        right_layout.addWidget(self.content_edit)
        
        # Action Bar
        action_bar = QHBoxLayout()
        self.lbl_status = QLabel("Saved")
        self.lbl_status.setStyleSheet("color: #a6e3a1; font-size: 12px;")
        
        btn_save = QPushButton("Save Note")
        btn_save.setFixedWidth(100)
        btn_save.setObjectName("primary_btn")
        btn_save.clicked.connect(self.save_note)
        
        action_bar.addWidget(self.lbl_status)
        action_bar.addStretch()
        action_bar.addWidget(btn_save)
        
        right_layout.addLayout(action_bar)

        layout.addWidget(right_panel, 2) # Stretch 2

    def load_notes(self):
        self.notes_list.clear()
        # Mock data loading
        notes = backend.list_notes()
        if not notes:
            # Add some dummy notes if empty for demo
            backend.add_note("Welcome Note", "This is your first secure note.")
            backend.add_note("Secrets", "Super secret stuff here.")
            notes = backend.list_notes()
            
        for note in notes:
            self.notes_list.addItem(note['title'])

    def display_note(self, index):
        if index < 0: return
        notes = backend.list_notes()
        if index < len(notes):
            note = notes[index]
            self.title_edit.setText(note['title'])
            self.content_edit.setPlainText(note['content'])
            self.lbl_status.setText("Synced")

    def new_note(self):
        self.title_edit.clear()
        self.content_edit.clear()
        self.title_edit.setFocus()
        self.notes_list.clearSelection()
        self.lbl_status.setText("New Note")

    def save_note(self):
        title = self.title_edit.text()
        content = self.content_edit.toPlainText()
        if not title:
            # Show error toast ideally
            return
            
        backend.add_note(title, content)
        self.load_notes()
        self.lbl_status.setText("Saved \N{CHECK MARK}")
