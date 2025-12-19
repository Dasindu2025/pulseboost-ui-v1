from PyQt6.QtWidgets import (
    QWidget, QLabel, QPushButton, QLineEdit,
    QVBoxLayout, QHBoxLayout, QGridLayout, QGraphicsOpacityEffect
)
from PyQt6.QtGui import QFont, QPixmap, QPainter, QPainterPath, QIcon
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QSize


def rounded_image(path, w, h, radius=30):
    pixmap = QPixmap(path).scaled(
        w, h,
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation
    )

    rounded = QPixmap(w, h)
    rounded.fill(Qt.GlobalColor.transparent)

    painter = QPainter(rounded)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    clip = QPainterPath()
    clip.addRoundedRect(0, 0, w, h, radius, radius)
    painter.setClipPath(clip)
    painter.drawPixmap(0, 0, pixmap)
    painter.end()

    label = QLabel()
    label.setPixmap(rounded)
    label.setFixedSize(w, h)
    return label


class SignupPage(QWidget):
    def __init__(self, switch_to_login):
        super().__init__()
        self.switch_to_login = switch_to_login
        self.setStyleSheet("background-color:#070B1F;")

        root = QHBoxLayout(self)
        root.setContentsMargins(70, 50, 70, 50)
        root.setSpacing(50)

        # ---------------- LEFT PANEL ----------------
        left = QVBoxLayout()
        left.setSpacing(20)

        logo = QLabel("PulseBoost")
        logo.setStyleSheet("color:#8B5CF6; font-size:18px; font-weight:600;")

        title = QLabel(
            "Turn Every <span style='color:#8B5CF6'>Frame</span><br>"
            "Into an Advantage."
        )
        title.setFont(QFont("Montserrat", 32, QFont.Weight.Bold))
        title.setStyleSheet("color:white;")

        input_style = """
        QLineEdit {
            background:#1F2937;
            border-radius:12px;
            padding:14px;
            color:white;
            font-size:14px;
        }
        """

        username = QLineEdit()
        username.setPlaceholderText("Username")
        username.setStyleSheet(input_style)

        email = QLineEdit()
        email.setPlaceholderText("Email")
        email.setStyleSheet(input_style)

        password = QLineEdit()
        password.setPlaceholderText("At least 8 characters")
        password.setEchoMode(QLineEdit.EchoMode.Password)
        password.setStyleSheet(input_style)

        signup = QPushButton("Sign up")
        signup.setStyleSheet("""
        QPushButton {
            background:white;
            color:black;
            padding:14px;
            border-radius:14px;
            font-size:14px;
            font-weight:600;
        }
        QPushButton:hover { background:#EDEDED; }
        """)

        divider = QLabel("—  Or  —")
        divider.setAlignment(Qt.AlignmentFlag.AlignCenter)
        divider.setStyleSheet("color:#777;")

        google = QPushButton("  Sign up with Google")
        google.setIcon(QIcon("assets/google.png"))
        google.setIconSize(QSize(22, 22))
        google.setStyleSheet("""
        QPushButton {
            background:#F3F9FA;
            padding:12px;
            border-radius:12px;
            font-size:13px;
            text-align:left;
        }
        """)

        facebook = QPushButton("  Sign up with Facebook")
        facebook.setIcon(QIcon("assets/facebook.png"))
        facebook.setIconSize(QSize(22, 22))
        facebook.setStyleSheet("""
        QPushButton {
            background:#F3F9FA;
            padding:12px;
            border-radius:12px;
            font-size:13px;
            text-align:left;
        }
        """)

        login_link = QLabel(
            "I have an account? <span style='color:#8B5CF6'>Sign in</span>"
        )
        login_link.setAlignment(Qt.AlignmentFlag.AlignCenter)
        login_link.setStyleSheet("color:#9CA3AF;")
        login_link.mousePressEvent = lambda e: self.switch_to_login()

        left.addWidget(logo)
        left.addSpacing(10)
        left.addWidget(title)
        left.addSpacing(10)
        left.addWidget(username)
        left.addWidget(email)
        left.addWidget(password)
        left.addWidget(signup)
        left.addWidget(divider)
        left.addWidget(google)
        left.addWidget(facebook)
        left.addWidget(login_link)
        left.addStretch()

        # ---------------- RIGHT IMAGES ----------------
        grid = QGridLayout()
        grid.setSpacing(28)

        imgs = [
            rounded_image("assets/img1.png", 280, 240),
            rounded_image("assets/img2.png", 300, 260),
            rounded_image("assets/img3.png", 320, 240),
            rounded_image("assets/img4.png", 300, 280),
        ]

        grid.addWidget(imgs[0], 0, 0)
        grid.addWidget(imgs[1], 0, 1)
        grid.addWidget(imgs[2], 1, 0)
        grid.addWidget(imgs[3], 1, 1)

        # Fade animation
        for img in imgs:
            eff = QGraphicsOpacityEffect()
            img.setGraphicsEffect(eff)
            anim = QPropertyAnimation(eff, b"opacity")
            anim.setDuration(800)
            anim.setStartValue(0)
            anim.setEndValue(1)
            anim.setEasingCurve(QEasingCurve.Type.OutCubic)
            anim.start()
            img.anim = anim

        root.addLayout(left, 1)
        root.addLayout(grid, 1)
