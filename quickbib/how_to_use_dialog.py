from PyQt6.QtWidgets import (
        QDialog,
        QVBoxLayout,
        QHBoxLayout,
        QPushButton,
        QLabel,
        QLineEdit,
        QScrollArea,
        QScroller,
        QFrame,
        QWidget,
)
from PyQt6.QtGui import QFont, QFontDatabase
from PyQt6.QtCore import Qt

from .helpers import copy_to_clipboard
from .i18n import tr


class HowToUseDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(tr('Example inputs for QuickBib'))
        # Match minimum width and compact breakpoint to the main window
        self.setMinimumSize(320, 300)
        self._compact_breakpoint = 460
        self._is_compact_layout = None
        self._row_widgets = []

        vbox = QVBoxLayout()
        vbox.setContentsMargins(12, 12, 12, 12)
        vbox.setSpacing(8)
        self.setLayout(vbox)

        self.header = QLabel(tr('Examples of what you can paste into QuickBib main window:'))
        self.header.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.header.setWordWrap(True)
        vbox.addWidget(self.header)

        # The examples scroll, so the dialog fits on short (phone) screens
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        QScroller.grabGesture(scroll.viewport(), QScroller.ScrollerGestureType.TouchGesture)
        vbox.addWidget(scroll, 1)

        content = QWidget()
        examples_vbox = QVBoxLayout(content)
        examples_vbox.setContentsMargins(0, 0, 0, 0)
        examples_vbox.setSpacing(8)

        # Intro text removed: examples are shown below as individual code widgets

        # Show individual example items as monospace, read-only code widgets
        # Choose a reliable monospace font: prefer system fixed font, fall back to Courier New
        try:
            code_font = QFontDatabase.systemFont(QFontDatabase.FixedFont)
            code_font.setPointSize(10)
        except Exception:
            code_font = QFont("Courier New", 10)

        # Ensure the font is treated as monospace/fixed-pitch
        code_font.setStyleHint(QFont.StyleHint.Monospace)
        code_font.setFixedPitch(True)

        examples = [
            (tr('DOI'), "10.1038/nphys1170"),
            (tr('DOI link'), "https://doi.org/10.1038/nphys1170"),
            (tr('arXiv URL'), "https://arxiv.org/abs/2411.08091"),
            (tr('arXiv ID'), "arXiv:2411.08091"),
            (tr('arXiv ID (short)'), "2411.08091"),
            (tr('Old arXiv ID'), "hep-th/9901001"),
            (tr('Journal URL (works with APS, AMS, ACS, PNAS, Nature, ScienceDirect...)'), "https://journals.aps.org/prl/abstract/10.1103/v6r7-4ph9"),
            (tr('Title (fuzzy search)'), "Projected Topological Branes"),
        ]

        # Create compact copyable boxes for each example
        for label_text, example_text in examples:
            lbl = QLabel(label_text)
            lbl.setWordWrap(True)
            examples_vbox.addWidget(lbl)
            text = example_text.strip()

            row = QHBoxLayout()
            field = QLineEdit()
            field.setReadOnly(True)
            field.setFont(code_font)
            field.setText(text)
            # Show the start of the text when it is too long for the field
            field.setCursorPosition(0)
            row.addWidget(field, 1)

            copy_btn = QPushButton(tr('Copy'))
            copy_btn.clicked.connect(lambda _=False, t=text: copy_to_clipboard(t))
            row.addWidget(copy_btn)

            examples_vbox.addLayout(row)
            self._row_widgets += [field, copy_btn]

        examples_vbox.addStretch(1)
        scroll.setWidget(content)

        btn_hbox = QHBoxLayout()
        btn_hbox.addStretch()
        self.close_btn = QPushButton(tr('✕ Close'))
        self.close_btn.clicked.connect(self.reject)
        btn_hbox.addWidget(self.close_btn)
        vbox.addLayout(btn_hbox)

        # Never open larger than the screen
        available = self.screen().availableSize()
        self.resize(min(700, available.width()), min(620, available.height()))
        self._apply_responsive_layout(self.width())

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._apply_responsive_layout(event.size().width())

    def _apply_responsive_layout(self, width: int) -> None:
        compact = width < self._compact_breakpoint
        if compact == self._is_compact_layout:
            return

        self._is_compact_layout = compact

        header_font = QFont()
        header_font.setPointSize(12 if compact else 14)
        header_font.setBold(True)
        self.header.setFont(header_font)

        # Taller fields and buttons are easier to tap on a phone
        for widget in self._row_widgets:
            widget.setFixedHeight(36 if compact else 26)
        self.close_btn.setFixedHeight(36 if compact else 28)
