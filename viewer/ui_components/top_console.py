"""
Top console toolbar for core simulation controls.
"""

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QFrame, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QSpinBox, QComboBox, QDoubleSpinBox, QCheckBox, QSlider, QGroupBox
)
from .collapsible_groupbox import CollapsibleGroupBox
from viewer.i18n import tr


class TopConsole(QFrame):
    """Top horizontal toolbar with core simulation controls"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_viewer = parent
        self.setup_ui()

    def setup_ui(self):
        """Create the top horizontal toolbar with core simulation controls (buttons only)"""
        self.setFrameShape(QFrame.Shape.StyledPanel)

        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(5)
        main_layout.setContentsMargins(10, 5, 10, 5)

        # Simulation Controls Group
        self.sim_group = QGroupBox(tr("Simulation Controls"))
        sim_layout = QHBoxLayout()
        sim_layout.setSpacing(10)

        self.start_btn = QPushButton(tr("Start"))
        self.pause_btn = QPushButton(tr("Pause"))
        self.reset_btn = QPushButton(tr("Reset"))
        for btn in (self.start_btn, self.pause_btn, self.reset_btn):
            btn.setMinimumWidth(70)
        sim_layout.addWidget(self.start_btn)
        sim_layout.addWidget(self.pause_btn)
        sim_layout.addWidget(self.reset_btn)
        sim_layout.addStretch()
        self.sim_group.setLayout(sim_layout)

        # Tools Group
        self.tools_group = QGroupBox(tr("Tools"))
        tools_layout = QHBoxLayout()
        tools_layout.setSpacing(10)

        self.inverse_design_btn = QPushButton(tr("Inverse Design"))
        self.thermal_btn = QPushButton(tr("Thermal"))
        self.theme_toggle_btn = QPushButton("☀️")
        self.theme_toggle_btn.setToolTip(tr("Toggle Light/Dark Mode"))
        self.theme_toggle_btn.setMaximumWidth(40)
        self.inverse_design_btn.setMinimumWidth(120)
        self.thermal_btn.setMinimumWidth(100)
        tools_layout.addWidget(self.inverse_design_btn)
        tools_layout.addWidget(self.thermal_btn)
        tools_layout.addWidget(self.theme_toggle_btn)
        tools_layout.addStretch()
        self.tools_group.setLayout(tools_layout)

        main_layout.addWidget(self.sim_group)
        main_layout.addWidget(self.tools_group)

    def refresh_language(self) -> None:
        """Re-apply translated text after a language switch."""
        self.sim_group.setTitle(tr("Simulation Controls"))
        self.tools_group.setTitle(tr("Tools"))
        self.start_btn.setText(tr("Start"))
        self.pause_btn.setText(tr("Pause"))
        self.reset_btn.setText(tr("Reset"))
        self.inverse_design_btn.setText(tr("Inverse Design"))
        self.thermal_btn.setText(tr("Thermal"))
        self.theme_toggle_btn.setToolTip(tr("Toggle Light/Dark Mode"))
