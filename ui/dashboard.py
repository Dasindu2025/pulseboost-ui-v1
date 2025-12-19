from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton, QComboBox, QHBoxLayout
)
from PyQt6.QtCore import QTimer
from ai.decision_engine import decide_optimization
from core.optimizer import execute_actions
from core.system_monitor import get_system_stats
from utils.logger import log_action


class DashboardWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PulseBoost Dashboard")
        self.setFixedSize(420, 380)

        layout = QVBoxLayout()
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(14)

        title = QLabel("Dashboard")
        title.setStyleSheet("font-size: 18px; font-weight: bold;")

        stats_row = QHBoxLayout()
        self.cpu_label = QLabel("CPU: -- %")
        self.ram_label = QLabel("RAM: -- %")

        self.cpu_label.setStyleSheet("background:#1a1f36; padding:10px; border-radius:8px;")
        self.ram_label.setStyleSheet("background:#1a1f36; padding:10px; border-radius:8px;")

        stats_row.addWidget(self.cpu_label)
        stats_row.addWidget(self.ram_label)

        self.profile = QComboBox()
        self.profile.addItems(["gaming", "work", "battery"])

        self.ai_reason = QLabel("AI Reason: waiting...")
        self.ai_reason.setWordWrap(True)

        optimize_btn = QPushButton("Apply Optimization")
        optimize_btn.clicked.connect(self.apply_optimization)

        layout.addWidget(title)
        layout.addLayout(stats_row)
        layout.addWidget(QLabel("Profile"))
        layout.addWidget(self.profile)
        layout.addWidget(self.ai_reason)
        layout.addSpacing(10)
        layout.addWidget(optimize_btn)

        self.setLayout(layout)

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_stats)
        self.timer.start(1000)

    def update_stats(self):
        stats = get_system_stats()
        self.cpu_label.setText(f"CPU: {stats['cpu']} %")
        self.ram_label.setText(f"RAM: {stats['ram']} %")

    def apply_optimization(self):
        profile = self.profile.currentText()

        decision = decide_optimization(profile)
        execution = execute_actions(decision["actions"])

        self.ai_reason.setText(
            "AI Reason: " + ", ".join(decision["reason"])
        )

        log_action({
            "decision": decision,
            "execution": execution
        })
