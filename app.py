import sys
from PyQt6.QtWidgets import QApplication
from ui.login import LoginWindow


def start_app():
    app = QApplication(sys.argv)

    window = LoginWindow()
    window.show()

    sys.exit(app.exec())
