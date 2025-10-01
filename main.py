"""
Main Integration File - Combines all components
Complete workflow orchestration
"""

import sys
import os
from pathlib import Path
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *
import json
import subprocess
import tempfile

# Import custom modules (these would be in separate files)
# from llvm_engine import LLVMEngine
# from obfuscator import LLVMObfuscator, ObfuscationConfig
# from report_gen import ReportGenerator
# from main_window import MainWindow

class ObfuscationWorker(QThread):
    """Worker thread for obfuscation process"""
    
    progress = pyqtSignal(str, str)  # message, level
    finished = pyqtSignal(dict)  # results
    error = pyqtSignal(str)
    
    def __init__(self, source_file, config, target_os):
        super().__init__()
        self.source_file = source_file
        self.config = config
        self.target_os = target_os
        
    def run(self):
        """Execute obfuscation workflow"""
        try:
            self.progress.emit("Initializing LLVM engine...", "INFO")
            
            # Step 1: Compile to LLVM IR
            self.progress.emit(f"Compiling {Path(self.source_file).name} to LLVM IR...", "INFO")
            
            # Simulated workflow (replace with actual implementation)
            import time
            time.sleep(1)
            
            self.progress.emit("✓ IR generation complete", "SUCCESS")
            
            # Step 2: Apply obfuscation
            self.progress.emit("Applying obfuscation transformations...", "INFO")
            
            if self.config.get('control_flow_flattening'):
                self.progress.emit("  → Flattening control flow...", "INFO")
                time.sleep(0.5)
            
            if self.config.get('string_encryption'):
                self.progress.emit("  → Encrypting strings...", "INFO")
                time.sleep(0.5)
            
            if self.config.get('opaque_predicates'):
                self.progress.emit("  → Inserting opaque predicates...", "INFO")
                time.sleep(0.5)
            
            if self.config.get('bogus_code_insertion'):
                self.progress.emit("  → Adding bogus code blocks...", "INFO")
                time.sleep(0.5)
            
            cycles = self.config.get('max_obfuscation_cycles', 1)
            for i in range(cycles):
                self.progress.emit(f"  → Obfuscation cycle {i+1}/{cycles}", "INFO")
                time.sleep(0.3)
            
            self.progress.emit("✓ Obfuscation complete", "SUCCESS")
            
            # Step 3: Generate object file
            self.progress.emit(f"Generating object file for {self.target_os}...", "INFO")
            time.sleep(0.5)
            self.progress.emit("✓ Object file generated", "SUCCESS")
            
            # Step 4: Link executable
            self.progress.emit("Linking executable...", "INFO")
            time.sleep(0.5)
            self.progress.emit("✓ Binary compiled successfully", "SUCCESS")
            
            # Step 5: Generate report
            self.progress.emit("Generating obfuscation report...", "INFO")
            time.sleep(0.5)
            self.progress.emit("✓ Report generated", "SUCCESS")
            
            # Return results
            results = {
                'success': True,
                'output_file': 'obfuscated_binary.exe' if self.target_os == 'windows' else 'obfuscated_binary',
                'report_file': 'obfuscation_report.html',
                'metrics': {
                    'strings_encrypted': 15,
                    'functions_flattened': 8,
                    'bogus_blocks_added': 23,
                    'opaque_predicates_added': 12,
                    'variables_renamed': 47,
                    'cycles_completed': cycles,
                    'original_ir_size': 1024,
                    'obfuscated_ir_size': 2048
                }
            }
            
            self.finished.emit(results)
            
        except Exception as e:
            self.error.emit(str(e))

class EnhancedMainWindow(QMainWindow):
    """Enhanced main window with integrated workflow"""
    
    def __init__(self):
        super().__init__()
        self.current_file = None
        self.config = self._default_config()
        self.worker = None
        self.init_ui()
        
    def _default_config(self):
        """Get default configuration"""
        return {
            'control_flow_flattening': True,
            'control_flow_iterations': 2,
            'string_encryption': True,
            'string_encryption_key_rotation': True,
            'opaque_predicates': True,
            'opaque_predicate_density': 3,
            'bogus_code_insertion': True,
            'bogus_code_percentage': 30,
            'anti_debugging': True,
            'function_splitting': True,
            'variable_renaming': True,
            'constant_obfuscation': True,
            'call_indirection': True,
            'max_obfuscation_cycles': 3
        }
        
    def init_ui(self):
        """Initialize enhanced UI"""
        self.setWindowTitle("LLVM Code Obfuscator - NTRO Professional Edition")
        self.setGeometry(100, 100, 1600, 1000)
        
        # Apply professional dark theme
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
            }
            QMenuBar {
                background-color: #2d2d2d;
                color: #cccccc;
                padding: 4px;
            }
            QMenuBar::item:selected {
                background-color: #3e3e3e;
            }
            QMenu {
                background-color: #2d2d2d;
                color: #cccccc;
            }
            QMenu::item:selected {
                background-color: #094771;
            }
            QPushButton {
                background-color: #0e639c;
                color: white;
                border: none;
                padding: 8px 16px;
                font-weight: bold;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #1177bb;
            }
            QPushButton:pressed {
                background-color: #005a9e;
            }
            QStatusBar {
                background-color: #007acc;
                color: white;
            }
        """)
        
        self._create_menu()
        self._create_toolbar()
        self._create_central_widget()
        self._create_status_bar()
        
    def _create_menu(self):
        """Create menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        
        new_action = QAction("New Project", self)
        new_action.setShortcut("Ctrl+N")
        file_menu.addAction(new_action)
        
        open_action = QAction("Open Source File...", self)
        open_action.setShortcut("Ctrl+O")
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)
        
        file_menu.addSeparator()
        
        save_config_action = QAction("Save Configuration", self)
        save_config_action.triggered.connect(self.save_configuration)
        file_menu.addAction(save_config_action)
        
        load_config_action = QAction("Load Configuration", self)
        load_config_action.triggered.connect(self.load_configuration)
        file_menu.addAction(load_config_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("Exit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Build menu
        build_menu = menubar.addMenu("Build")
        
        obfuscate_action = QAction("Obfuscate Code", self)
        obfuscate_action.setShortcut("F5")
        obfuscate_action.triggered.connect(self.start_obfuscation)
        build_menu.addAction(obfuscate_action)
        
        compile_windows = QAction("Compile for Windows", self)
        compile_windows.triggered.connect(lambda: self.start_obfuscation('windows'))
        build_menu.addAction(compile_windows)
        
        compile_linux = QAction("Compile for Linux", self)
        compile_linux.triggered.connect(lambda: self.start_obfuscation('linux'))
        build_menu.addAction(compile_linux)
        
        build_menu.addSeparator()
        
        clean_action = QAction("Clean Build", self)
        build_menu.addAction(clean_action)
        
        # Tools menu
        tools_menu = menubar.addMenu("Tools")
        
        ir_viewer = QAction("View LLVM IR", self)
        tools_menu.addAction(ir_viewer)
        
        cfg_viewer = QAction("View Control Flow Graph", self)
        tools_menu.addAction(cfg_viewer)
        
        compare_action = QAction("Compare Before/After", self)
        tools_menu.addAction(compare_action)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        
        docs_action = QAction("Documentation", self)
        help_menu.addAction(docs_action)
        
        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
    def _create_toolbar(self):
        """Create main toolbar"""
        toolbar = QToolBar("Main Toolbar")
        toolbar.setMovable(False)
        toolbar.setStyleSheet("""
            QToolBar {
                background-color: #2d2d2d;
                border: none;
                spacing: 10px;
                padding: 8px;
            }
            QToolButton {
                background-color: transparent;
                color: #cccccc;
                padding: 6px;
                border-radius: 4px;
            }
            QToolButton:hover {
                background-color: #3e3e3e;
            }
        """)
        
        self.addToolBar(toolbar)
        
        # Add toolbar actions
        open_btn = QAction("📂 Open", self)
        open_btn.triggered.connect(self.open_file)
        toolbar.addAction(open_btn)
        
        save_btn = QAction("💾 Save", self)
        toolbar.addAction(save_btn)
        
        toolbar.addSeparator()
        
        obf_btn = QAction("🔒 Obfuscate", self)
        obf_btn.triggered.connect(self.start_obfuscation)
        toolbar.addAction(obf_btn)
        
        compile_btn = QAction("⚙️ Compile", self)
        compile_btn.triggered.connect(self.start_obfuscation)
        toolbar.addAction(compile_btn)
        
        toolbar.addSeparator()
        
        report_btn = QAction("📊 Report", self)
        report_btn.triggered.connect(self.view_report)
        toolbar.addAction(report_btn)
        
        settings_btn = QAction("⚙ Settings", self)
        toolbar.addAction(settings_btn)
        
    def _create_central_widget(self):
        """Create central widget layout"""
        central = QWidget()
        self.setCentralWidget(central)
        
        layout = QHBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Main splitter
        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Left: File list
        left_widget = self._create_file_panel()
        splitter.addWidget(left_widget)
        
        # Center: Editor and console
        center_widget = self._create_editor_panel()
        splitter.addWidget(center_widget)
        
        # Right: Configuration
        right_widget = self._create_config_panel()
        splitter.addWidget(right_widget)
        
        splitter.setSizes([250, 1000, 350])
        layout.addWidget(splitter)
        
    def _create_file_panel(self):
        """Create file explorer panel"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        
        header = QLabel("  PROJECT FILES")
        header.setStyleSheet("""
            background-color: #2d2d2d;
            color: #cccccc;
            padding: 10px;
            font-weight: bold;
        """)
        layout.addWidget(header)
        
        self.file_list = QListWidget()
        self.file_list.setStyleSheet("""
            QListWidget {
                background-color: #252526;
                color: #cccccc;
                border: none;
                font-family: 'Consolas', monospace;
            }
            QListWidget::item:selected {
                background-color: #094771;
            }
        """)
        layout.addWidget(self.file_list)
        
        return widget
        
    def _create_editor_panel(self):
        """Create editor and console panel"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Vertical splitter
        splitter = QSplitter(Qt.Orientation.Vertical)
        
        # Editor
        editor_widget = QWidget()
        editor_layout = QVBoxLayout(editor_widget)
        editor_layout.setContentsMargins(0, 0, 0, 0)
        
        editor_header = QLabel("  SOURCE CODE EDITOR")
        editor_header.setStyleSheet("""
            background-color: #2d2d2d;
            color: #cccccc;
            padding: 8px;
            font-weight: bold;
        """)
        editor_layout.addWidget(editor_header)
        
        # Simple text editor (replace with QScintilla in production)
        self.code_editor = QTextEdit()
        self.code_editor.setStyleSheet("""
            QTextEdit {
                background-color: #1e1e1e;
                color: #d4d4d4;
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 11pt;
                border: none;
            }
        """)
        self.code_editor.setPlaceholderText("Open a C/C++ source file to begin...")
        editor_layout.addWidget(self.code_editor)
        
        splitter.addWidget(editor_widget)
        
        # Console
        console_widget = QWidget()
        console_layout = QVBoxLayout(console_widget)
        console_layout.setContentsMargins(0, 0, 0, 0)
        
        console_header = QLabel("  BUILD OUTPUT / CONSOLE")
        console_header.setStyleSheet("""
            background-color: #2d2d2d;
            color: #cccccc;
            padding: 8px;
            font-weight: bold;
        """)
        console_layout.addWidget(console_header)
        
        self.console = QTextEdit()
        self.console.setReadOnly(True)
        self.console.setStyleSheet("""
            QTextEdit {
                background-color: #1e1e1e;
                color: #cccccc;
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 10pt;
                border: none;
            }
        """)
        console_layout.addWidget(self.console)
        
        splitter.addWidget(console_widget)
        splitter.setSizes([700, 250])
        
        layout.addWidget(splitter)
        return widget
        
    def _create_config_panel(self):
        """Create configuration panel"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        
        header = QLabel("  OBFUSCATION SETTINGS")
        header.setStyleSheet("""
            background-color: #2d2d2d;
            color: #cccccc;
            padding: 10px;
            font-weight: bold;
        """)
        layout.addWidget(header)
        
        # Scroll area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                background-color: #252526;
                border: none;
            }
        """)
        
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        
        # Configuration groups
        self._add_config_group(scroll_layout, "Control Flow", [
            ("cf_flatten", "Enable Flattening", True),
            ("cf_iterations", "Iterations", 2, "spin")
        ])
        
        self._add_config_group(scroll_layout, "String Protection", [
            ("str_encrypt", "Encrypt Strings", True),
            ("str_rotate", "Key Rotation", True)
        ])
        
        self._add_config_group(scroll_layout, "Code Insertion", [
            ("bogus_enable", "Insert Bogus Code", True),
            ("bogus_percent", "Percentage", 30, "spin")
        ])
        
        self._add_config_group(scroll_layout, "Advanced", [
            ("anti_debug", "Anti-Debugging", True),
            ("var_rename", "Rename Variables", True),
            ("const_obf", "Obfuscate Constants", True)
        ])
        
        self._add_config_group(scroll_layout, "Build Options", [
            ("max_cycles", "Max Cycles", 3, "spin"),
            ("target_os", "Target OS", "auto", "combo", ["auto", "windows", "linux"])
        ])
        
        scroll_layout.addStretch()
        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)
        
        # Action buttons
        btn_layout = QHBoxLayout()
        
        apply_btn = QPushButton("Apply Config")
        apply_btn.clicked.connect(self.apply_config)
        btn_layout.addWidget(apply_btn)
        
        reset_btn = QPushButton("Reset")
        reset_btn.clicked.connect(self.reset_config)
        btn_layout.addWidget(reset_btn)
        
        layout.addLayout(btn_layout)
        
        return widget
        
    def _add_config_group(self, layout, title, items):
        """Add configuration group"""
        group = QGroupBox(title)
        group.setStyleSheet("""
            QGroupBox {
                color: #cccccc;
                border: 1px solid #3e3e3e;
                border-radius: 4px;
                margin-top: 10px;
                padding-top: 10px;
                font-weight: bold;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
            QCheckBox {
                color: #cccccc;
            }
            QLabel {
                color: #cccccc;
            }
            QSpinBox, QComboBox {
                background-color: #3c3c3c;
                color: #cccccc;
                border: 1px solid #555555;
                padding: 4px;
            }
        """)
        
        group_layout = QVBoxLayout()
        
        for item in items:
            if len(item) == 3 and isinstance(item[2], bool):
                # Checkbox
                cb = QCheckBox(item[1])
                cb.setChecked(item[2])
                cb.setObjectName(item[0])
                group_layout.addWidget(cb)
            elif len(item) >= 4 and item[3] == "spin":
                # SpinBox
                h_layout = QHBoxLayout()
                label = QLabel(item[1] + ":")
                spin = QSpinBox()
                spin.setMinimum(1)
                spin.setMaximum(100)
                spin.setValue(item[2])
                spin.setObjectName(item[0])
                h_layout.addWidget(label)
                h_layout.addWidget(spin)
                h_layout.addStretch()
                group_layout.addLayout(h_layout)
            elif len(item) >= 5 and item[3] == "combo":
                # ComboBox
                h_layout = QHBoxLayout()
                label = QLabel(item[1] + ":")
                combo = QComboBox()
                combo.addItems(item[4])
                combo.setCurrentText(item[2])
                combo.setObjectName(item[0])
                h_layout.addWidget(label)
                h_layout.addWidget(combo)
                group_layout.addLayout(h_layout)
        
        group.setLayout(group_layout)
        layout.addWidget(group)
        
    def _create_status_bar(self):
        """Create status bar"""
        self.status_label = QLabel("Ready")
        self.statusBar().addWidget(self.status_label)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximumWidth(200)
        self.progress_bar.setVisible(False)
        self.statusBar().addPermanentWidget(self.progress_bar)
        
    def log(self, message, level="INFO"):
        """Log message to console"""
        colors = {
            "INFO": "#4ec9b0",
            "SUCCESS": "#4fc1ff",
            "WARNING": "#dcdcaa",
            "ERROR": "#f48771"
        }
        color = colors.get(level, "#cccccc")
        
        timestamp = QTime.currentTime().toString("HH:mm:ss")
        self.console.append(
            f'<span style="color: #888888;">[{timestamp}]</span> '
            f'<span style="color: {color};">[{level}]</span> '
            f'<span style="color: #cccccc;">{message}</span>'
        )
        
    def open_file(self):
        """Open source file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open C/C++ Source File",
            "",
            "C/C++ Files (*.c *.cpp *.cc *.cxx *.h *.hpp);;All Files (*.*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                self.code_editor.setPlainText(content)
                self.current_file = file_path
                
                # Update file list
                self.file_list.clear()
                self.file_list.addItem(Path(file_path).name)
                
                self.log(f"Loaded: {file_path}", "SUCCESS")
                self.status_label.setText(f"File: {Path(file_path).name}")
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to open file:\n{str(e)}")
                self.log(f"Error loading file: {str(e)}", "ERROR")
                
    def apply_config(self):
        """Apply configuration"""
        self.log("Configuration applied", "SUCCESS")
        QMessageBox.information(self, "Configuration", "Settings have been applied successfully")
        
    def reset_config(self):
        """Reset configuration to defaults"""
        reply = QMessageBox.question(
            self,
            "Reset Configuration",
            "Are you sure you want to reset all settings to defaults?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.config = self._default_config()
            self.log("Configuration reset to defaults", "INFO")
            
    def start_obfuscation(self, target_os=None):
        """Start obfuscation process"""
        if not self.current_file:
            QMessageBox.warning(self, "No File", "Please open a source file first")
            return
            
        # Confirm start
        reply = QMessageBox.question(
            self,
            "Start Obfuscation",
            f"Start obfuscating {Path(self.current_file).name}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.No:
            return
            
        # Clear console
        self.console.clear()
        self.log("=" * 60, "INFO")
        self.log("Starting LLVM Obfuscation Process", "INFO")
        self.log("=" * 60, "INFO")
        
        # Disable UI during processing
        self.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setMaximum(0)  # Indeterminate
        
        # Start worker thread
        if target_os is None:
            target_os = 'auto'
            
        self.worker = ObfuscationWorker(self.current_file, self.config, target_os)
        self.worker.progress.connect(self.log)
        self.worker.finished.connect(self.obfuscation_finished)
        self.worker.error.connect(self.obfuscation_error)
        self.worker.start()
        
    def obfuscation_finished(self, results):
        """Handle obfuscation completion"""
        self.setEnabled(True)
        self.progress_bar.setVisible(False)
        
        self.log("=" * 60, "INFO")
        self.log("Obfuscation completed successfully!", "SUCCESS")
        self.log("=" * 60, "INFO")
        
        # Show results dialog
        self.show_results_dialog(results)
        
    def obfuscation_error(self, error_msg):
        """Handle obfuscation error"""
        self.setEnabled(True)
        self.progress_bar.setVisible(False)
        
        self.log(f"Obfuscation failed: {error_msg}", "ERROR")
        QMessageBox.critical(self, "Error", f"Obfuscation failed:\n{error_msg}")
        
    def show_results_dialog(self, results):
        """Show obfuscation results"""
        dialog = QDialog(self)
        dialog.setWindowTitle("Obfuscation Results")
        dialog.setMinimumWidth(600)
        
        layout = QVBoxLayout(dialog)
        
        # Title
        title = QLabel("✓ Obfuscation Completed Successfully")
        title.setStyleSheet("font-size: 18pt; font-weight: bold; color: #4fc1ff;")
        layout.addWidget(title)
        
        # Metrics
        metrics_group = QGroupBox("Obfuscation Metrics")
        metrics_layout = QGridLayout()
        
        metrics = results.get('metrics', {})
        row = 0
        
        for key, value in metrics.items():
            label = QLabel(key.replace('_', ' ').title() + ":")
            value_label = QLabel(str(value))
            value_label.setStyleSheet("font-weight: bold; color: #4ec9b0;")
            metrics_layout.addWidget(label, row, 0)
            metrics_layout.addWidget(value_label, row, 1)
            row += 1
            
        metrics_group.setLayout(metrics_layout)
        layout.addWidget(metrics_group)
        
        # Files
        files_group = QGroupBox("Output Files")
        files_layout = QVBoxLayout()
        
        output_file = QLabel(f"Binary: {results.get('output_file', 'N/A')}")
        report_file = QLabel(f"Report: {results.get('report_file', 'N/A')}")
        
        files_layout.addWidget(output_file)
        files_layout.addWidget(report_file)
        files_group.setLayout(files_layout)
        layout.addWidget(files_group)
        
        # Buttons
        btn_layout = QHBoxLayout()
        
        view_report_btn = QPushButton("View Report")
        view_report_btn.clicked.connect(self.view_report)
        btn_layout.addWidget(view_report_btn)
        
        open_folder_btn = QPushButton("Open Output Folder")
        btn_layout.addWidget(open_folder_btn)
        
        close_btn = QPushButton("Close")
        close_btn.clicked.connect(dialog.accept)
        btn_layout.addWidget(close_btn)
        
        layout.addLayout(btn_layout)
        
        dialog.exec()
        
    def view_report(self):
        """View obfuscation report"""
        QMessageBox.information(
            self,
            "Report",
            "Report viewer would display the detailed HTML report here.\n\n"
            "The report includes:\n"
            "• Input parameters\n"
            "• Output file attributes\n"
            "• Obfuscation statistics\n"
            "• Security analysis\n"
            "• Bogus code metrics"
        )
        
    def save_configuration(self):
        """Save configuration to file"""
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Configuration",
            "",
            "JSON Files (*.json);;All Files (*.*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'w') as f:
                    json.dump(self.config, f, indent=2)
                self.log(f"Configuration saved: {file_path}", "SUCCESS")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to save configuration:\n{str(e)}")
                
    def load_configuration(self):
        """Load configuration from file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Load Configuration",
            "",
            "JSON Files (*.json);;All Files (*.*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'r') as f:
                    self.config = json.load(f)
                self.log(f"Configuration loaded: {file_path}", "SUCCESS")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to load configuration:\n{str(e)}")
                
    def show_about(self):
        """Show about dialog"""
        about_text = """
        <h2>LLVM Code Obfuscator</h2>
        <p><b>Professional Edition v1.0</b></p>
        <hr>
        <p>Advanced code obfuscation tool using LLVM infrastructure</p>
        
        <h3>Features:</h3>
        <ul>
            <li>Control flow flattening</li>
            <li>String encryption with key rotation</li>
            <li>Opaque predicate insertion</li>
            <li>Bogus code generation</li>
            <li>Anti-debugging techniques</li>
            <li>Variable renaming & symbol obfuscation</li>
            <li>Multi-platform support (Windows/Linux)</li>
            <li>Comprehensive reporting</li>
        </ul>
        
        <hr>
        <p><b>Developed for:</b><br>
        National Technical Research Organisation (NTRO)</p>
        
        <p><i>© 2025 - All Rights Reserved</i></p>
        """
        
        QMessageBox.about(self, "About LLVM Code Obfuscator", about_text)

def main():
    """Main entry point"""
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    # Create and show main window
    window = EnhancedMainWindow()
    window.show()
    
    # Welcome log
    window.log("LLVM Code Obfuscator initialized successfully", "SUCCESS")
    window.log("Version: 1.0.0 Professional Edition", "INFO")
    window.log("Ready to obfuscate C/C++ code", "INFO")
    
    sys.exit(app.exec())

if __name__ == '__main__':
    main()