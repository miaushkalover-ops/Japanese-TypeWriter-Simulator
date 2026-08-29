import os
from PySide6.QtWidgets import (
    QMainWindow, QVBoxLayout, QWidget, QLabel, QScrollArea, QPlainTextEdit,
    QFileDialog
)
from PySide6.QtGui import QKeySequence, QShortcut

from .character_grid import CharacterGrid


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Japanese Typewriter Simulator")
        self.resize(1000, 700)

        main_widget = QWidget()
        main_widget.setObjectName("main_widget")
        main_layout = QVBoxLayout(main_widget)
        main_layout.setContentsMargins(18, 18, 18, 18)
        main_layout.setSpacing(12)

        info = QLabel('Use WASD to move cursor, Space to move to a new line & Ctrl+S to save files')
        info.setObjectName("info_label")
        info.setStyleSheet("""
            QLabel#info_label {
                color: #4b3b2d;
                background: transparent;
                font-family: "Noto Sans", "Segoe UI", sans-serif;
                font-size: 12px;
                font-weight: 600;
                padding: 4px 8px;
            }
        """)
        main_layout.addWidget(info)

        self.text_field = QPlainTextEdit()
        self.text_field.setReadOnly(True)
        self.text_field.setMaximumHeight(120)
        self.text_field.setObjectName("main_text_field")
        self.text_field.setStyleSheet("""
            QPlainTextEdit#main_text_field {
                background-color: #f7f0e2;
                color: #2f261d;
                border: 1px solid #d8c9a9;
                border-radius: 8px;
                padding: 12px;
                font-family: "Noto Serif", "Georgia", serif;
                font-size: 18px;
                selection-background-color: #d8c7a0;
                selection-color: #1f1a17;
            }
        """)
        main_layout.addWidget(self.text_field)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        self.character_grid = CharacterGrid()
        scroll_area.setWidget(self.character_grid)
        main_layout.addWidget(scroll_area)

        self.character_grid.symbol_triggered.connect(self.print_character)

        self.setCentralWidget(main_widget)
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                            stop:0 #f6efe6, stop:1 #efe0c4);
            }

            QWidget#main_widget {
                background: transparent;
            }

            QScrollArea {
                background: transparent;
                border: none;
            }
        """)

        self.character_grid.update_focus()

        self.save_shortcut = QShortcut(QKeySequence('Ctrl+S'), self)
        self.save_shortcut.activated.connect(self.save_file_dialog)
        
    def print_character(self, char: str) -> None:
        self.text_field.insertPlainText(char)

    def save_file_dialog(self) -> None:
        file_filter = (
            'Text files (*.txt);;'
            'Markdown files (*.md);;'
            'Log files (*.log);;'
            'All files (*.*)'
        )

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            caption='Save current file...',
            dir=os.path.expanduser('~/Desktop'),
            filter=file_filter,
        )

        if file_path:
            self.write_text_to_file(file_path)

    def write_text_to_file(self, path) -> None:
        try:
            text_to_save = self.text_field.toPlainText()

            with open(path, 'w', encoding='utf-8') as f:
                f.write(text_to_save)
            
        except Exception as e:
            print(f'Error: {e}')