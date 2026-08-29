from PySide6.QtWidgets import QWidget, QGridLayout
from PySide6.QtCore import Qt, Signal

from data.kanji_table import get_table_kanji_table
from .character_slug import CharacterSlug
from audio.sound_manager import SoundManager


class CharacterGrid(QWidget):
    symbol_triggered = Signal(str)

    def __init__(self, cols=75, rows=35, parent=None):
        super().__init__(parent)

        self._cols = cols
        self._rows = rows

        self._buttons_matrix = []

        layout = QGridLayout(self)
        layout.setSpacing(1)
        layout.setContentsMargins(0, 0, 0, 0)

        self._current_x = 0
        self._current_y = 0

        self._sound_manager = SoundManager()

        kanji_table = get_table_kanji_table()

        for row_index, row in enumerate(kanji_table):
            buttons_row = []

            for col_index, column in enumerate(row):
                char_ = column.kanji
                btn = CharacterSlug(char_)
                layout.addWidget(btn, row_index, col_index)
                buttons_row.append(btn)

            self._buttons_matrix.append(buttons_row)

        self.update_focus()

    def update_focus(self) -> None:
        if not self._buttons_matrix:
            return

        target_button = self._buttons_matrix[self._current_y][self._current_x]
        target_button.setFocus()

    def keyPressEvent(self, event):
        if event.isAutoRepeat():
            return

        key = event.key()

        row_count = len(self._buttons_matrix)
        if row_count > 0:
            current_row_len = len(self._buttons_matrix[self._current_y])
        else:
            current_row_len = 0

        if key == Qt.Key.Key_W:
            self._current_y = max(0, self._current_y - 1)
            self.update_focus()
            self._sound_manager.play_move()
            return
        elif key == Qt.Key.Key_S:
            self._current_y = min(row_count - 1, self._current_y + 1)
            self.update_focus()
            self._sound_manager.play_move()
            return
        elif key == Qt.Key.Key_A:
            self._current_x = max(0, self._current_x - 1)
            self.update_focus()
            self._sound_manager.play_move()
            return
        elif key == Qt.Key.Key_D:
            self._current_x = min(current_row_len - 1, self._current_x + 1)
            self.update_focus()
            self._sound_manager.play_move()
            return
        elif key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            active_btn = self._buttons_matrix[self._current_y][self._current_x]
            self.symbol_triggered.emit(active_btn.character)
            self._sound_manager.play_type()
            return
        elif key == Qt.Key.Key_Space:
            self.symbol_triggered.emit('\n')
            self._sound_manager.play_bell()
            return
        else:
            super().keyPressEvent(event)