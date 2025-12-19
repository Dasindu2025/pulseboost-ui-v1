from PyQt6.QtWidgets import QApplication
import sys
from ui.signup import SignupPage

app = QApplication(sys.argv)
w = SignupPage(lambda: None)
w.resize(1280, 720)
w.show()
sys.exit(app.exec())