from PySide6.QtCore import QUrl
from PySide6.QtMultimedia import QSoundEffect

from pathlib import Path


class SoundManager:
    def __init__(self):
        sound_dir = Path(__file__).resolve().parent / 'sounds'

        self._type_sound = self._load_sound(sound_dir / 'type.wav')
        self._bell_sound = self._load_sound(sound_dir / 'bell.wav')
        self._move_sound = self._load_sound(sound_dir / 'move.wav') 

    def _load_sound(self, path: Path) -> QSoundEffect:
        sound = QSoundEffect()
        sound.setSource(QUrl.fromLocalFile(str(path)))
        sound.setVolume(0.7)
        return sound

    def play_type(self) -> None:
        self._type_sound.play()

    def play_bell(self) -> None:
        self._bell_sound.play()

    def play_move(self) -> None:
        self._move_sound.play()