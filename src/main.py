from PySide6.QtWidgets import QApplication
from UI.main_window import MainWindow


def main(*args, **kwargs) -> None:
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()

if __name__ == '__main__':
    main()
