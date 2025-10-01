"""
Main GUI Window - VSCode-like Professional Interface
"""

from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *
from PyQt6.Qsci import QsciScintilla, QsciLexerCPP, QsciLexerPython
import sys
import os
from pathlib import Path

class CodeEditor(QsciScintilla):
    """Advanced code editor with syntax highlighting"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Set up the editor
        self.setUtf8(True)
        self.setMarginType(0, QsciScintilla.MarginType.NumberMargin)
        self.setMarginWidth(0, "00000")
        self.setMarginsForegroundColor(QColor("#888888"))
        self.setMarginsBackgroundColor(QColor("#1e1e1e"))
        
        # Indentation
        self.setIndentationsUseTabs(False)
        self.setTabWidth(4)
        self.setIndentationGuides(True)
        self.setAutoIndent(True)
        
        # Current line highlighting
        self.setCaretLineVisible(True)
        self.setCaretLineBackgroundColor(QColor("#2a2a2a"))
        self.setCaretForegroundColor(QColor("#ffffff"))
        
        # Brace matching
        self.setBraceMatching(QsciScintilla.BraceMatch.SloppyBraceMatch)
        self.setMatchedBraceBackgroundColor(QColor("#4a4a4a"))
        
        # Set C++ lexer for syntax highlighting
        self.lexer = QsciLexerCPP(self)
        self.setLexer(self.lexer)
        self._setup_dark_theme()
        
        # Code folding
        self.setFolding(QsciScintilla.FoldStyle.BoxedTreeFoldStyle)
        
    def _setup_dark_theme(self):
        """Configure VSCode dark theme colors"""
        self.setPaper(QColor("#1e1e1e"))
        self.setColor(QColor("#d4d4d4"))
        
        if self.lexer:
            self.lexer.setDefaultPaper(QColor("#1e1e1e"))
            self.lexer.setDefaultColor(QColor("#d4d4d4"))
            self.lexer.setColor(QColor("#569cd6"), QsciLexerCPP.Keyword)
            self.lexer.setColor(QColor("#4ec9b0"), QsciLexerCPP.KeywordSet2)
            self.lexer.setColor(QColor("#ce9178"), QsciLexerCPP.DoubleQuotedString)
            self.lexer.setColor(QColor("#6a9955"), QsciLexerCPP.Comment)
            self.lexer.setColor(QColor("#b5cea8"), QsciLexerCPP.Number)
            self.lexer.setColor(QColor("#9cdcfe"), QsciLexerCPP.Identifier)

class OutputPanel(QTextEdit):
    """Console-like output panel"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setReadOnly(True)
        self.setStyleSheet("""
            QTextEdit {
                background-color: #1e1e1e;
                color: #cccccc;
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 10pt;
                border: none;
            }
        """)
        
    def log(self, message: str, level: str = "INFO"):
        """Log message with level"""
        colors = {
            "INFO": "#4ec9b0",
            "WARNING": "#dcdcaa",
            "ERROR": "#f48771",
            "SUCCESS": "#4fc1ff"
        }
        color = colors.get(level, "#cccccc")
        self.append(f'<span style="color: {color};">[{level}]</span> {message}')

class ConfigPanel(QWidget):
    """Configuration panel for obfuscation settings"""
    
    config_changed = pyqtSignal(dict)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(8)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Title
        title = QLabel("Obfuscation Configuration")
        title.setStyleSheet("font-size: 14pt; font-weight: bold; color: #4fc1ff;")
        layout.addWidget(title)
        
        # Scroll area for settings
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        
        # Control Flow
        self.cf_group = self._create_group("Control Flow Obfuscation")
        self.cf_enabled = self._create_checkbox("Enable Control Flow Flattening", True)
        self.cf_iterations = self._create_spinbox("Iterations", 1, 10, 2)
        self.cf_group.layout().addWidget(self.cf_enabled)
        self.cf_group.layout().addWidget(self.cf_iterations)
        scroll_layout.addWidget(self.cf_group)
        
        # String Encryption
        self.str_group = self._create_group("String Encryption")
        self.str_enabled = self._create_checkbox("Enable String Encryption", True)
        self.str_rotation = self._create_checkbox("Key Rotation", True)
        self.str_group.layout().addWidget(self.str_enabled)
        self.str_group.layout().addWidget(self.str_rotation)
        scroll_layout.addWidget(self.str_group)
        
        # Opaque Predicates
        self.op_group = self._create_group("Opaque Predicates")
        self.op_enabled = self._create_checkbox("Enable Opaque Predicates", True)
        self.op_density = self._create_spinbox("Density per Function", 1, 10, 3)
        self.op_group.layout().addWidget(self.op_enabled)
        self.op_group.layout().addWidget(self.op_density)
        scroll_layout.addWidget(self.op_group)
        
        # Bogus Code
        self.bogus_group = self._create_group("Bogus Code Insertion")
        self.bogus_enabled = self._create_checkbox("Enable Bogus Code", True)
        self.bogus_percent = self._create_spinbox("Code Percentage", 10, 100, 30)
        self.bogus_group.layout().addWidget(self.bogus_enabled)
        self.bogus_group.layout().addWidget(self.bogus_percent)
        scroll_layout.addWidget(self.bogus_group)
        
        # Advanced Options
        self.adv_group = self._create_group("Advanced Options")
        self.anti_debug = self._create_checkbox("Anti-Debugging", True)
        self.func_split = self._create_checkbox("Function Splitting", True)
        self.var_rename = self._create_checkbox("Variable Renaming", True)
        self.const_obf = self._create_checkbox("Constant Obfuscation", True)
        self.call_indir = self._create_checkbox("Call Indirection", True)
        self.adv_group.layout().addWidget(self.anti_debug)
        self.adv_group.layout().addWidget(self.func_split)
        self.adv_group.layout().addWidget(self.var_rename)
        self.adv_group.layout().addWidget(self.const_obf)
        self.adv_group.layout().addWidget(self.call_indir)
        scroll_layout.addWidget(self.adv_group)
        
        # Obfuscation Cycles
        self.cycles_group = self._create_group("Obfuscation Cycles")
        self.max_cycles = self._create_spinbox("Maximum Cycles", 1, 10, 3)
        self.cycles_group.layout().addWidget(self.max_cycles)
        scroll_layout.addWidget(self.cycles_group)
        
        scroll_layout.addStretch()
        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)
        
        # Apply button
        apply_btn = QPushButton("Apply Configuration")
        apply_btn.setStyleSheet("""
            QPushButton {
                background-color: #0e639c;
                color: white;
                border: none;
                padding: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #1177bb;
            }
        """)
        apply_btn.clicked.connect(self._emit_config)
        layout.addWidget(apply_btn)
        
    def _create_group(self, title: str) -> QGroupBox:
        group = QGroupBox(title)
        group.setStyleSheet("""
            QGroupBox {
                color: #cccccc;
                border: 1px solid #3e3e3e;
                border-radius: 4px;
                margin-top: 8px;
                font-weight: bold;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 3px;
            }
        """)
        layout = QVBoxLayout()
        group.setLayout(layout)
        return group
    
    def _create_checkbox(self, label: str, checked: bool = False) -> QCheckBox:
        cb = QCheckBox(label)
        cb.setChecked(checked)
        cb.setStyleSheet("color: #cccccc;")
        return cb
    
    def _create_spinbox(self, label: str, min_val: int, max_val: int, default: int) -> QWidget:
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        
        lbl = QLabel(label + ":")
        lbl.setStyleSheet("color: #cccccc;")
        
        spinbox = QSpinBox()
        spinbox.setMinimum(min_val)
        spinbox.setMaximum(max_val)
        spinbox.setValue(default)
        spinbox.setStyleSheet("""
            QSpinBox {
                background-color: #3c3c3c;
                color: #cccccc;
                border: 1px solid #555555;
                padding: 2px;
            }
        """)
        
        layout.addWidget(lbl)
        layout.addWidget(spinbox)
        layout.addStretch()
        
        container.spinbox = spinbox
        return container
    
    def _emit_config(self):
        config = {
            'control_flow_flattening': self.cf_enabled.isChecked(),
            'control_flow_iterations': self.cf_iterations.spinbox.value(),
            'string_encryption': self.str_enabled.isChecked(),
            'string_encryption_key_rotation': self.str_rotation.isChecked(),
            'opaque_predicates': self.op_enabled.isChecked(),
            'opaque_predicate_density': self.op_density.spinbox.value(),
            'bogus_code_insertion': self.bogus_enabled.isChecked(),
            'bogus_code_percentage': self.bogus_percent.spinbox.value(),
            'anti_debugging': self.anti_debug.isChecked(),
            'function_splitting': self.func_split.isChecked(),
            'variable_renaming': self.var_rename.isChecked(),
            'constant_obfuscation': self.const_obf.isChecked(),
            'call_indirection': self.call_indir.isChecked(),
            'max_obfuscation_cycles': self.max_cycles.spinbox.value()
        }
        self.config_changed.emit(config)
    
    def get_config(self) -> dict:
        self._emit_config()
        return {}

class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.current_file = None
        self.config = {}
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle("LLVM Code Obfuscator - Professional Edition")
        self.setGeometry(100, 100, 1400, 900)
        
        # Apply dark theme
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
            }
            QMenuBar {
                background-color: #2d2d2d;
                color: #cccccc;
                border-bottom: 1px solid #3e3e3e;
            }
            QMenuBar::item:selected {
                background-color: #3e3e3e;
            }
            QMenu {
                background-color: #2d2d2d;
                color: #cccccc;
                border: 1px solid #3e3e3e;
            }
            QMenu::item:selected {
                background-color: #094771;
            }
            QStatusBar {
                background-color: #007acc;
                color: white;
            }
            QSplitter::handle {
                background-color: #3e3e3e;
            }
        """)
        
        # Create menu bar
        self._create_menu_bar()
        
        # Create toolbar
        self._create_toolbar()
        
        # Central widget with splitters
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Main horizontal splitter
        h_splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Left panel - File explorer (simplified)
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(0, 0, 0, 0)
        
        explorer_label = QLabel("  EXPLORER")
        explorer_label.setStyleSheet("""
            background-color: #2d2d2d;
            color: #cccccc;
            padding: 8px;
            font-weight: bold;
        """)
        left_layout.addWidget(explorer_label)
        
        self.file_tree = QTreeWidget()
        self.file_tree.setHeaderHidden(True)
        self.file_tree.setStyleSheet("""
            QTreeWidget {
                background-color: #252526;
                color: #cccccc;
                border: none;
            }
            QTreeWidget::item:selected {
                background-color: #094771;
            }
        """)
        left_layout.addWidget(self.file_tree)
        
        h_splitter.addWidget(left_panel)
        
        # Center panel - Code editor and output
        center_panel = QWidget()
        center_layout = QVBoxLayout(center_panel)
        center_layout.setContentsMargins(0, 0, 0, 0)
        
        # Vertical splitter for editor and output
        v_splitter = QSplitter(Qt.Orientation.Vertical)
        
        # Code editor
        editor_container = QWidget()
        editor_layout = QVBoxLayout(editor_container)
        editor_layout.setContentsMargins(0, 0, 0, 0)
        
        editor_header = QLabel("  SOURCE CODE")
        editor_header.setStyleSheet("""
            background-color: #2d2d2d;
            color: #cccccc;
            padding: 6px;
            font-weight: bold;
        """)
        editor_layout.addWidget(editor_header)
        
        self.code_editor = CodeEditor()
        editor_layout.addWidget(self.code_editor)
        
        v_splitter.addWidget(editor_container)
        
        # Output panel
        output_container = QWidget()
        output_layout = QVBoxLayout(output_container)
        output_layout.setContentsMargins(0, 0, 0, 0)
        
        output_header = QLabel("  OUTPUT / LOGS")
        output_header.setStyleSheet("""
            background-color: #2d2d2d;
            color: #cccccc;
            padding: 6px;
            font-weight: bold;
        """)
        output_layout.addWidget(output_header)
        
        self.output_panel = OutputPanel()
        output_layout.addWidget(self.output_panel)
        
        v_splitter.addWidget(output_container)
        v_splitter.setSizes([600, 200])
        
        center_layout.addWidget(v_splitter)
        h_splitter.addWidget(center_panel)
        
        # Right panel - Configuration
        self.config_panel = ConfigPanel()
        self.config_panel.config_changed.connect(self._on_config_changed)
        h_splitter.addWidget(self.config_panel)
        
        h_splitter.setSizes([200, 900, 300])
        main_layout.addWidget(h_splitter)
        
        # Status bar
        self.statusBar().showMessage("Ready")
        
        # Welcome message
        self.output_panel.log("LLVM Code Obfuscator initialized", "SUCCESS")
        self.output_panel.log("Load a C/C++ file to begin obfuscation", "INFO")
        
    def _create_menu_bar(self):
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        
        open_action = QAction("Open Source File", self)
        open_action.setShortcut("Ctrl+O")
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)
        
        save_action = QAction("Save Obfuscated Code", self)
        save_action.setShortcut("Ctrl+S")
        save_action.triggered.connect(self.save_file)
        file_menu.addAction(save_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("Exit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Build menu
        build_menu = menubar.addMenu("Build")
        
        obfuscate_action = QAction("Obfuscate Code", self)
        obfuscate_action.setShortcut("F5")
        obfuscate_action.triggered.connect(self.obfuscate_code)
        build_menu.addAction(obfuscate_action)
        
        compile_action = QAction("Compile to Binary", self)
        compile_action.setShortcut("Ctrl+B")
        compile_action.triggered.connect(self.compile_binary)
        build_menu.addAction(compile_action)
        
        # View menu
        view_menu = menubar.addMenu("View")
        
        report_action = QAction("View Report", self)
        report_action.triggered.connect(self.show_report)
        view_menu.addAction(report_action)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        
        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
    def _create_toolbar(self):
        toolbar = self.addToolBar("Main Toolbar")
        toolbar.setStyleSheet("""
            QToolBar {
                background-color: #2d2d2d;
                border-bottom: 1px solid #3e3e3e;
                spacing: 3px;
                padding: 4px;
            }
            QToolButton {
                background-color: transparent;
                color: #cccccc;
                border: none;
                padding: 6px;
            }
            QToolButton:hover {
                background-color: #3e3e3e;
            }
        """)
        
        # Open button
        open_btn = QAction("📁 Open", self)
        open_btn.triggered.connect(self.open_file)
        toolbar.addAction(open_btn)
        
        # Save button
        save_btn = QAction("💾 Save", self)
        save_btn.triggered.connect(self.save_file)
        toolbar.addAction(save_btn)
        
        toolbar.addSeparator()
        
        # Obfuscate button
        obf_btn = QAction("🔒 Obfuscate", self)
        obf_btn.triggered.connect(self.obfuscate_code)
        toolbar.addAction(obf_btn)
        
        # Compile button
        compile_btn = QAction("⚙️ Compile", self)
        compile_btn.triggered.connect(self.compile_binary)
        toolbar.addAction(compile_btn)
        
        toolbar.addSeparator()
        
        # Report button
        report_btn = QAction("📊 Report", self)
        report_btn.triggered.connect(self.show_report)
        toolbar.addAction(report_btn)
    
    def _on_config_changed(self, config: dict):
        self.config = config
        self.output_panel.log("Configuration updated", "INFO")
    
    def open_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Source File",
            "",
            "C/C++ Files (*.c *.cpp *.cc *.h *.hpp);;All Files (*.*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'r') as f:
                    content = f.read()
                self.code_editor.setText(content)
                self.current_file = file_path
                self.output_panel.log(f"Loaded: {file_path}", "SUCCESS")
                self.statusBar().showMessage(f"Loaded: {Path(file_path).name}")
            except Exception as e:
                self.output_panel.log(f"Error loading file: {str(e)}", "ERROR")
    
    def save_file(self):
        if not self.current_file:
            file_path, _ = QFileDialog.getSaveFileName(
                self,
                "Save File",
                "",
                "C/C++ Files (*.c *.cpp);;All Files (*.*)"
            )
            if file_path:
                self.current_file = file_path
        
        if self.current_file:
            try:
                with open(self.current_file, 'w') as f:
                    f.write(self.code_editor.text())
                self.output_panel.log(f"Saved: {self.current_file}", "SUCCESS")
            except Exception as e:
                self.output_panel.log(f"Error saving file: {str(e)}", "ERROR")
    
    def obfuscate_code(self):
        self.output_panel.log("Starting obfuscation process...", "INFO")
        # This would call the actual obfuscation engine
        QMessageBox.information(self, "Obfuscation", "Obfuscation would run here with the integrated engine")
    
    def compile_binary(self):
        self.output_panel.log("Starting compilation...", "INFO")
        QMessageBox.information(self, "Compilation", "Binary compilation would run here")
    
    def show_report(self):
        QMessageBox.information(self, "Report", "Detailed report viewer would open here")
    
    def show_about(self):
        QMessageBox.about(
            self,
            "About LLVM Code Obfuscator",
            "<h2>LLVM Code Obfuscator</h2>"
            "<p>Professional Edition v1.0</p>"
            "<p>Advanced code obfuscation using LLVM infrastructure</p>"
            "<p>Developed for NTRO</p>"
        )

def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()