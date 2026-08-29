from PySide6.QtWidgets import QPushButton
from PySide6.QtCore import Qt


class CharacterSlug(QPushButton):
    def __init__(self, character: str, parent=None):
        super().__init__(character, parent)

        self._character = character

        self.setFixedSize(28, 28)
        
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)

        self.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                            stop:0 #fffaf2, stop:1 #f0e3cf);
                color: #2f261d;
                border: 1px solid #cbb997;
                border-radius: 6px;
                padding: 0px; /* Убираем отступы, чтобы не раздувать 28px */
                font-family: "Noto Serif", "Georgia", serif;
                font-weight: 600;
                font-size: 11px;
            }

            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                            stop:0 #fffef9, stop:1 #e8d8b4);
                border: 1px solid #b89f74;
            }

            QPushButton:focus {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                            stop:0 #f7d98d, stop:1 #e9b85d);
                color: #201a15;
                border: 2px solid #9a6d2a;
                outline: none;
            }

            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                            stop:0 #e2c596, stop:1 #d7af6a);
            }
        """)

    @property
    def character(self) -> str:
        return self._character

    def keyPressEvent(self, event):
        parent = self.parentWidget()
        if parent is not None:
            parent.keyPressEvent(event)
            return

        super().keyPressEvent(event)
