"""
Branded application header bar.

A slim, always-visible top bar that carries the product identity (mmx
Mechanicals), a live simulation status pill, and the language toggle
(EN / PT-BR). Purely additive UI chrome - it does not own any simulation
state itself, it only reflects/dispatches through callbacks the main window
wires up.
"""

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QLabel, QPushButton, QFrame

from viewer.i18n import tr, get_language

STATUS_STYLES = {
    "idle": ("#64748b", "#e2e8f0"),      # slate text on light-slate chip
    "running": ("#166534", "#bbf7d0"),   # green text on light-green chip
    "paused": ("#92400e", "#fde68a"),    # amber text on light-amber chip
}

STATUS_STYLES_DARK = {
    "idle": ("#cbd5e1", "#334155"),
    "running": ("#86efac", "#14532d"),
    "paused": ("#fde68a", "#78350f"),
}


class HeaderBar(QFrame):
    """Top-of-window brand bar with status pill + language toggle."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("HeaderBar")
        self.setFixedHeight(56)
        self._is_dark = False

        layout = QHBoxLayout(self)
        layout.setContentsMargins(18, 6, 14, 6)
        layout.setSpacing(12)

        # --- Brand mark: "mmx" (bold) + "Mechanicals" (accent) ---
        brand_box = QVBoxLayout()
        brand_box.setSpacing(0)

        brand_row = QHBoxLayout()
        brand_row.setSpacing(4)
        mmx_label = QLabel("mmx")
        mmx_label.setObjectName("HeaderBrandBold")
        mech_label = QLabel("Mechanicals")
        mech_label.setObjectName("HeaderBrandAccent")
        brand_row.addWidget(mmx_label)
        brand_row.addWidget(mech_label)
        brand_row.addStretch()

        self.tagline_label = QLabel(tr("Navier-Stokes Flow Simulator"))
        self.tagline_label.setObjectName("HeaderTagline")

        brand_box.addLayout(brand_row)
        brand_box.addWidget(self.tagline_label)

        layout.addLayout(brand_box)
        layout.addStretch()

        # --- Live status pill ---
        self.status_pill = QLabel(tr("Idle"))
        self.status_pill.setObjectName("HeaderStatusPill")
        self.status_pill.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._status_key = "idle"
        self._apply_status_style()
        layout.addWidget(self.status_pill)

        # --- Theme toggle is kept in the sidebar (already wired there) ---
        # --- Language toggle (EN / PT-BR) ---
        self.lang_btn = QPushButton("EN ▸ PT")
        self.lang_btn.setObjectName("HeaderLangBtn")
        self.lang_btn.setToolTip(tr("Switch language / Mudar idioma"))
        self.lang_btn.setFixedWidth(84)
        layout.addWidget(self.lang_btn)

    def set_status(self, status_key: str) -> None:
        """status_key: one of 'idle', 'running', 'paused'."""
        if status_key not in STATUS_STYLES:
            return
        self._status_key = status_key
        label = {"idle": tr("Idle"), "running": tr("Running"), "paused": tr("Paused")}[status_key]
        self.status_pill.setText(label)
        self._apply_status_style()

    def set_dark_mode(self, is_dark: bool) -> None:
        self._is_dark = is_dark
        self._apply_status_style()

    def _apply_status_style(self) -> None:
        palette = STATUS_STYLES_DARK if self._is_dark else STATUS_STYLES
        fg, bg = palette[self._status_key]
        self.status_pill.setStyleSheet(
            f"background-color: {bg}; color: {fg}; border-radius: 10px; "
            f"padding: 4px 14px; font-weight: 600; font-size: 11px;"
        )

    def refresh_language(self) -> None:
        """Re-apply translated strings after a language switch."""
        self.tagline_label.setText(tr("Navier-Stokes Flow Simulator"))
        self.set_status(self._status_key)
        self.lang_btn.setToolTip(tr("Switch language / Mudar idioma"))
        self.lang_btn.setText("PT ▸ EN" if get_language() == "pt" else "EN ▸ PT")
