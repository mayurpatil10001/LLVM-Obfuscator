"""
Obfuscation Process Visualizer - Professional GUI Component
Real-time visualization of obfuscation transformations with VSCode-like interface
"""

from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *
from PyQt6.QtCharts import *
import sys
import json
from typing import Dict, List
import time
from datetime import datetime

class ObfuscationMetricsWidget(QWidget):
    """Real-time metrics display widget"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.metrics_data = {}
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Title
        title = QLabel("Obfuscation Metrics")
        title.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #ffffff;
                padding: 10px;
                background: linear-gradient(90deg, #007ACC, #005A9E);
                border-radius: 5px;
            }
        """)
        layout.addWidget(title)
        
        # Metrics grid
        self.metrics_grid = QGridLayout()
        self.metric_cards = {}
        
        # Create metric cards
        metrics = [
            ("Strings Encrypted", "strings_encrypted", "#4CAF50"),
            ("Functions Flattened", "functions_flattened", "#2196F3"),
            ("Bogus Blocks", "bogus_blocks_added", "#FF9800"),
            ("Opaque Predicates", "opaque_predicates_added", "#9C27B0"),
            ("Size Increase", "size_increase_percent", "#F44336"),
            ("Cycles Completed", "cycles_completed", "#00BCD4")
        ]
        
        for i, (name, key, color) in enumerate(metrics):
            card = self.create_metric_card(name, "0", color)
            self.metric_cards[key] = card
            row, col = divmod(i, 3)
            self.metrics_grid.addWidget(card, row, col)
        
        layout.addLayout(self.metrics_grid)
        
    def create_metric_card(self, title: str, value: str, color: str) -> QWidget:
        """Create a metric display card"""
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #2a2a2a, stop:1 #1e1e1e);
                border: 2px solid {color};
                border-radius: 10px;
                padding: 15px;
                margin: 5px;
            }}
        """)
        
        layout = QVBoxLayout(card)
        
        title_label = QLabel(title)
        title_label.setStyleSheet(f"""
            QLabel {{
                color: {color};
                font-size: 12px;
                font-weight: bold;
                margin-bottom: 5px;
            }}
        """)
        
        value_label = QLabel(value)
        value_label.setStyleSheet("""
            QLabel {
                color: #ffffff;
                font-size: 24px;
                font-weight: bold;
            }
        """)
        value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        
        # Store reference to value label for updates
        card.value_label = value_label
        
        return card
        
    def update_metrics(self, metrics: Dict):
        """Update displayed metrics"""
        self.metrics_data = metrics
        
        for key, card in self.metric_cards.items():
            value = metrics.get(key, 0)
            if key == "size_increase_percent":
                card.value_label.setText(f"{value:.1f}%")
            else:
                card.value_label.setText(str(value))

class ProgressVisualizationWidget(QWidget):
    """Advanced progress visualization with charts"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        self.progress_data = []
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Title
        title = QLabel("Transformation Progress")
        title.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #ffffff;
                padding: 10px;
                background: linear-gradient(90deg, #673AB7, #512DA8);
                border-radius: 5px;
            }
        """)
        layout.addWidget(title)
        
        # Progress bars container
        progress_container = QWidget()
        progress_layout = QVBoxLayout(progress_container)
        
        # Create progress bars for different transformations
        self.progress_bars = {}
        transformations = [
            ("String Encryption", "#4CAF50"),
            ("Control Flow Flattening", "#2196F3"),
            ("Opaque Predicates", "#FF9800"),
            ("Bogus Code Insertion", "#9C27B0"),
            ("Anti-Debug Injection", "#F44336")
        ]
        
        for name, color in transformations:
            bar_widget = self.create_progress_bar(name, color)
            self.progress_bars[name] = bar_widget
            progress_layout.addWidget(bar_widget)
        
        layout.addWidget(progress_container)
        
        # Chart view for real-time metrics
        self.chart_view = self.create_metrics_chart()
        layout.addWidget(self.chart_view)
        
    def create_progress_bar(self, name: str, color: str) -> QWidget:
        """Create a styled progress bar"""
        widget = QWidget()
        layout = QHBoxLayout(widget)
        
        label = QLabel(name)
        label.setStyleSheet(f"""
            QLabel {{
                color: {color};
                font-weight: bold;
                min-width: 150px;
            }}
        """)
        
        progress = QProgressBar()
        progress.setStyleSheet(f"""
            QProgressBar {{
                border: 2px solid {color};
                border-radius: 5px;
                text-align: center;
                background-color: #1e1e1e;
                color: white;
                font-weight: bold;
            }}
            QProgressBar::chunk {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {color}, stop:1 {self.lighten_color(color)});
                border-radius: 3px;
            }}
        """)
        progress.setMinimum(0)
        progress.setMaximum(100)
        progress.setValue(0)
        
        layout.addWidget(label)
        layout.addWidget(progress)
        
        widget.progress_bar = progress
        return widget
        
    def lighten_color(self, color: str) -> str:
        """Lighten a hex color for gradient effect"""
        color_map = {
            "#4CAF50": "#81C784",
            "#2196F3": "#64B5F6",
            "#FF9800": "#FFB74D",
            "#9C27B0": "#BA68C8",
            "#F44336": "#E57373"
        }
        return color_map.get(color, color)
        
    def create_metrics_chart(self) -> QChartView:
        """Create real-time metrics chart"""
        chart = QChart()
        chart.setTitle("Obfuscation Progress Over Time")
        chart.setTitleBrush(QBrush(QColor("#ffffff")))
        chart.setBackgroundBrush(QBrush(QColor("#1e1e1e")))
        
        # Create line series
        self.size_series = QLineSeries()
        self.size_series.setName("Code Size Increase (%)")
        self.size_series.setColor(QColor("#4CAF50"))
        
        self.complexity_series = QLineSeries()
        self.complexity_series.setName("Complexity Score")
        self.complexity_series.setColor(QColor("#2196F3"))
        
        chart.addSeries(self.size_series)
        chart.addSeries(self.complexity_series)
        
        # Configure axes
        axis_x = QValueAxis()
        axis_x.setTitleText("Time (seconds)")
        axis_x.setTitleBrush(QBrush(QColor("#ffffff")))
        axis_x.setLabelsBrush(QBrush(QColor("#ffffff")))
        
        axis_y = QValueAxis()
        axis_y.setTitleText("Value")
        axis_y.setTitleBrush(QBrush(QColor("#ffffff")))
        axis_y.setLabelsBrush(QBrush(QColor("#ffffff")))
        
        chart.addAxis(axis_x, Qt.AlignmentFlag.AlignBottom)
        chart.addAxis(axis_y, Qt.AlignmentFlag.AlignLeft)
        
        self.size_series.attachAxis(axis_x)
        self.size_series.attachAxis(axis_y)
        self.complexity_series.attachAxis(axis_x)
        self.complexity_series.attachAxis(axis_y)
        
        chart_view = QChartView(chart)
        chart_view.setRenderHint(QPainter.RenderHint.Antialiasing)
        chart_view.setMinimumHeight(300)
        
        return chart_view
        
    def update_progress(self, transformation: str, progress: int):
        """Update progress for a specific transformation"""
        if transformation in self.progress_bars:
            self.progress_bars[transformation].progress_bar.setValue(progress)
            
    def add_data_point(self, timestamp: float, size_increase: float, complexity: float):
        """Add data point to real-time chart"""
        self.size_series.append(timestamp, size_increase)
        self.complexity_series.append(timestamp, complexity)
        
        # Keep only last 50 points for performance
        if self.size_series.count() > 50:
            self.size_series.removePoints(0, 1)
            self.complexity_series.removePoints(0, 1)

class LogViewerWidget(QWidget):
    """Professional log viewer with filtering and search"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Title and controls
        header = QHBoxLayout()
        
        title = QLabel("Transformation Log")
        title.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #ffffff;
                padding: 10px;
                background: linear-gradient(90deg, #FF5722, #E64A19);
                border-radius: 5px;
            }
        """)
        
        # Filter controls
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["All", "Info", "Warning", "Error", "Debug"])
        self.filter_combo.setStyleSheet("""
            QComboBox {
                background-color: #2a2a2a;
                color: white;
                border: 1px solid #555;
                padding: 5px;
                border-radius: 3px;
            }
        """)
        
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search logs...")
        self.search_box.setStyleSheet("""
            QLineEdit {
                background-color: #2a2a2a;
                color: white;
                border: 1px solid #555;
                padding: 5px;
                border-radius: 3px;
            }
        """)
        
        header.addWidget(title)
        header.addStretch()
        header.addWidget(QLabel("Filter:"))
        header.addWidget(self.filter_combo)
        header.addWidget(self.search_box)
        
        layout.addLayout(header)
        
        # Log display
        self.log_display = QTextEdit()
        self.log_display.setReadOnly(True)
        self.log_display.setStyleSheet("""
            QTextEdit {
                background-color: #1e1e1e;
                color: #ffffff;
                border: 1px solid #555;
                font-family: 'Consolas', 'Monaco', monospace;
                font-size: 12px;
            }
        """)
        
        layout.addWidget(self.log_display)
        
        # Connect signals
        self.filter_combo.currentTextChanged.connect(self.filter_logs)
        self.search_box.textChanged.connect(self.search_logs)
        
    def add_log_entry(self, level: str, message: str, timestamp: str = None):
        """Add a log entry with color coding"""
        if timestamp is None:
            timestamp = datetime.now().strftime("%H:%M:%S")
            
        color_map = {
            "Info": "#4CAF50",
            "Warning": "#FF9800", 
            "Error": "#F44336",
            "Debug": "#9C27B0"
        }
        
        color = color_map.get(level, "#ffffff")
        
        html_entry = f"""
        <div style="margin: 5px 0; padding: 5px; border-left: 3px solid {color};">
            <span style="color: #888;">[{timestamp}]</span>
            <span style="color: {color}; font-weight: bold;">[{level}]</span>
            <span style="color: #ffffff;">{message}</span>
        </div>
        """
        
        self.log_display.append(html_entry)
        
    def filter_logs(self, filter_text: str):
        """Filter logs by level"""
        # Implementation for filtering would go here
        pass
        
    def search_logs(self, search_text: str):
        """Search through logs"""
        # Implementation for searching would go here
        pass

class ObfuscationVisualizerMain(QWidget):
    """Main visualizer widget combining all components"""
    
    # Signals for communication
    metrics_updated = pyqtSignal(dict)
    progress_updated = pyqtSignal(str, int)
    log_added = pyqtSignal(str, str, str)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        self.start_time = time.time()
        
        # Connect internal signals
        self.metrics_updated.connect(self.metrics_widget.update_metrics)
        self.progress_updated.connect(self.progress_widget.update_progress)
        self.log_added.connect(self.log_widget.add_log_entry)
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Create splitter for resizable panels
        main_splitter = QSplitter(Qt.Orientation.Vertical)
        
        # Top section: Metrics and Progress
        top_splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Metrics widget
        self.metrics_widget = ObfuscationMetricsWidget()
        top_splitter.addWidget(self.metrics_widget)
        
        # Progress widget  
        self.progress_widget = ProgressVisualizationWidget()
        top_splitter.addWidget(self.progress_widget)
        
        # Set equal sizes
        top_splitter.setSizes([400, 600])
        
        main_splitter.addWidget(top_splitter)
        
        # Bottom section: Log viewer
        self.log_widget = LogViewerWidget()
        main_splitter.addWidget(self.log_widget)
        
        # Set splitter sizes (top 70%, bottom 30%)
        main_splitter.setSizes([700, 300])
        
        layout.addWidget(main_splitter)
        
        # Apply dark theme
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: #ffffff;
            }
            QSplitter::handle {
                background-color: #555;
            }
            QSplitter::handle:horizontal {
                width: 3px;
            }
            QSplitter::handle:vertical {
                height: 3px;
            }
        """)
        
    def update_obfuscation_metrics(self, metrics: Dict):
        """Update all metrics displays"""
        self.metrics_updated.emit(metrics)
        
        # Add data point to chart
        current_time = time.time() - self.start_time
        size_increase = metrics.get('size_increase_percent', 0)
        complexity = self.calculate_complexity_score(metrics)
        
        self.progress_widget.add_data_point(current_time, size_increase, complexity)
        
    def update_transformation_progress(self, transformation: str, progress: int):
        """Update progress for specific transformation"""
        self.progress_updated.emit(transformation, progress)
        
    def add_log_message(self, level: str, message: str):
        """Add log message"""
        self.log_added.emit(level, message, "")
        
    def calculate_complexity_score(self, metrics: Dict) -> float:
        """Calculate overall complexity score"""
        score = 0
        score += metrics.get('strings_encrypted', 0) * 2
        score += metrics.get('functions_flattened', 0) * 5
        score += metrics.get('opaque_predicates_added', 0) * 3
        score += metrics.get('bogus_blocks_added', 0) * 1
        return min(score, 100)
        
    def reset_visualization(self):
        """Reset all visualizations"""
        self.start_time = time.time()
        
        # Reset progress bars
        for bar_widget in self.progress_widget.progress_bars.values():
            bar_widget.progress_bar.setValue(0)
            
        # Clear chart data
        self.progress_widget.size_series.clear()
        self.progress_widget.complexity_series.clear()
        
        # Clear logs
        self.log_widget.log_display.clear()
        
        self.add_log_message("Info", "Visualization reset - Ready for new obfuscation process")

# Utility functions for integration
def create_visualizer_widget(parent=None) -> ObfuscationVisualizerMain:
    """Factory function to create visualizer widget"""
    return ObfuscationVisualizerMain(parent)

def demo_visualizer():
    """Demo function to test the visualizer"""
    import sys
    
    app = QApplication(sys.argv)
    
    # Set dark theme for the application
    app.setStyle('Fusion')
    
    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Window, QColor(30, 30, 30))
    palette.setColor(QPalette.ColorRole.WindowText, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.Base, QColor(42, 42, 42))
    palette.setColor(QPalette.ColorRole.AlternateBase, QColor(66, 66, 66))
    palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(0, 0, 0))
    palette.setColor(QPalette.ColorRole.ToolTipText, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.Text, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.Button, QColor(53, 53, 53))
    palette.setColor(QPalette.ColorRole.ButtonText, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.BrightText, QColor(255, 0, 0))
    palette.setColor(QPalette.ColorRole.Link, QColor(42, 130, 218))
    palette.setColor(QPalette.ColorRole.Highlight, QColor(42, 130, 218))
    palette.setColor(QPalette.ColorRole.HighlightedText, QColor(0, 0, 0))
    
    app.setPalette(palette)
    
    # Create and show visualizer
    visualizer = create_visualizer_widget()
    visualizer.setWindowTitle("LLVM Obfuscation Visualizer - Professional Interface")
    visualizer.resize(1200, 800)
    visualizer.show()
    
    # Simulate some data updates
    import threading
    import random
    
    def simulate_obfuscation():
        time.sleep(1)
        
        transformations = [
            "String Encryption",
            "Control Flow Flattening", 
            "Opaque Predicates",
            "Bogus Code Insertion",
            "Anti-Debug Injection"
        ]
        
        for i in range(100):
            # Update progress
            for trans in transformations:
                progress = min(100, i * 2 + random.randint(0, 10))
                visualizer.update_transformation_progress(trans, progress)
            
            # Update metrics
            metrics = {
                'strings_encrypted': i + random.randint(0, 5),
                'functions_flattened': i // 2 + random.randint(0, 2),
                'bogus_blocks_added': i * 3 + random.randint(0, 10),
                'opaque_predicates_added': i + random.randint(0, 3),
                'size_increase_percent': i * 1.5 + random.uniform(0, 5),
                'cycles_completed': min(3, i // 30)
            }
            visualizer.update_obfuscation_metrics(metrics)
            
            # Add log messages
            if i % 10 == 0:
                level = random.choice(["Info", "Warning", "Debug"])
                messages = [
                    "Processing function transformations...",
                    "Applying string encryption...",
                    "Inserting opaque predicates...",
                    "Generating bogus code blocks...",
                    "Optimizing control flow..."
                ]
                visualizer.add_log_message(level, random.choice(messages))
            
            time.sleep(0.1)
    
    # Start simulation in background thread
    thread = threading.Thread(target=simulate_obfuscation)
    thread.daemon = True
    thread.start()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    demo_visualizer()