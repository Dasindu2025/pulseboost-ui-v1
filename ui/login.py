from PyQt6.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QGridLayout
)
from PyQt6.QtGui import QPixmap, QPainter, QPainterPath, QFont, QIcon
from PyQt6.QtCore import Qt, QSize


# ---------- Rounded Image ----------
def rounded_image(path, w, h, radius=28):
    pix = QPixmap(path).scaled(
        w, h,
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation
    )

    rounded = QPixmap(w, h)
    rounded.fill(Qt.GlobalColor.transparent)

    painter = QPainter(rounded)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    path_clip = QPainterPath()
    path_clip.addRoundedRect(0, 0, w, h, radius, radius)
    painter.setClipPath(path_clip)
    painter.drawPixmap(0, 0, pix)
    painter.end()

    lbl = QLabel()
    lbl.setPixmap(rounded)
    lbl.setFixedSize(w, h)
    return lbl


# ================= LOGIN PAGE =================
class LoginPage(QWidget):
    def __init__(self, go_signup_callback):
        super().__init__()
        self.go_signup = go_signup_callback

        self.setStyleSheet("background:#FFFFFF;")

        main = QHBoxLayout(self)
        main.setContentsMargins(70, 50, 70, 50)
        main.setSpacing(60)

        # -------- LEFT PANEL --------
        left = QVBoxLayout()
        left.setSpacing(16)

        logo = QLabel("PulseBoost")
        logo.setStyleSheet("color:#6C4CFF; font-size:16px; font-weight:600;")

        title = QLabel(
            "We Give <span style='color:#6C4CFF'>Gaming</span><br>"
            "Place To Get Powers<br>"
            "Of Ace Winners"
        )
        title.setFont(QFont("Inter", 30, QFont.Weight.Bold))
        title.setStyleSheet("color:#0A0A0A;")

        label_style = "color:#555; font-size:12px;"
        input_style = """
        QLineEdit {
            background:#F4F6FB;
            border-radius:10px;
            padding:12px;
            font-size:13px;
        }
        """

        email_lbl = QLabel("Email")
        email_lbl.setStyleSheet(label_style)
        email = QLineEdit()
        email.setPlaceholderText("Example@email.com")
        email.setStyleSheet(input_style)

        pass_lbl = QLabel("Password")
        pass_lbl.setStyleSheet(label_style)
        password = QLineEdit()
        password.setPlaceholderText("At least 8 characters")
        password.setEchoMode(QLineEdit.EchoMode.Password)
        password.setStyleSheet(input_style)

        forgot = QLabel("Forgot Password?")
        forgot.setStyleSheet("color:#6C4CFF; font-size:11px;")
        forgot.setAlignment(Qt.AlignmentFlag.AlignRight)

        signin = QPushButton("Sign in")
        signin.setStyleSheet("""
        QPushButton {
            background:#0E2433;
            color:white;
            padding:14px;
            border-radius:12px;
            font-size:14px;
        }
        QPushButton:hover { background:#143347; }
        """)

        divider = QLabel("Or")
        divider.setAlignment(Qt.AlignmentFlag.AlignCenter)
        divider.setStyleSheet("color:#AAA;")

        google = QPushButton("  Sign in with Google")
        google.setIcon(QIcon("assets/google.png"))
        google.setIconSize(QSize(18, 18))
        google.setStyleSheet("""
        QPushButton {
            background:#F6FAFB;
            padding:12px;
            border-radius:12px;
            text-align:left;
        }
        """)

        facebook = QPushButton("  Sign in with Facebook")
        facebook.setIcon(QIcon("assets/facebook.png"))
        facebook.setIconSize(QSize(18, 18))
        facebook.setStyleSheet("""
        QPushButton {
            background:#F6FAFB;
            padding:12px;
            border-radius:12px;
            text-align:left;
        }
        """)

        signup = QLabel(
            "Don't you have an account? "
            "<span style='color:#6C4CFF'>Sign up</span>"
        )
        signup.setStyleSheet("font-size:12px; color:#555;")
        signup.setAlignment(Qt.AlignmentFlag.AlignCenter)
        signup.mousePressEvent = lambda e: self.go_signup()

        left.addWidget(logo)
        left.addSpacing(10)
        left.addWidget(title)
        left.addSpacing(10)
        left.addWidget(email_lbl)
        left.addWidget(email)
        left.addWidget(pass_lbl)
        left.addWidget(password)
        left.addWidget(forgot)
        left.addWidget(signin)
        left.addWidget(divider)
        left.addWidget(google)
        left.addWidget(facebook)
        left.addWidget(signup)
        left.addStretch()

        # -------- RIGHT IMAGE GRID --------
        grid = QGridLayout()
        grid.setSpacing(22)

        img1 = rounded_image("assets/img1.png", 260, 220)
        img2 = rounded_image("assets/img2.png", 260, 220)
        img3 = rounded_image("assets/img3.png", 260, 220)
        img4 = rounded_image("assets/img4.png", 260, 220)

        grid.addWidget(img1, 0, 0)
        grid.addWidget(img2, 0, 1)
        grid.addWidget(img3, 1, 0)
        grid.addWidget(img4, 1, 1)

        main.addLayout(left, 1)
        main.addLayout(grid, 1)
