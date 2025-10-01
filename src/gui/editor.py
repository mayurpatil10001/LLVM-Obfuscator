"""
Advanced Code Editor Component
QScintilla-based editor with syntax highlighting and code analysis
"""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QColor, QFont
from PyQt6.Qsci import QsciScintilla, QsciLexerCPP, QsciLexerPython
import re

class CodeEditor(QsciScintilla):
    """Professional code editor with advanced features"""
    
    file_modified = pyqtSignal(bool)
    cursor_position_changed = pyqtSignal(int, int)  # line, column
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.filename = None
        self.setup_editor()
        self.setup_signals()
        
    def setup_editor(self):
        """Configure editor appearance and behavior"""
        
        # Font
        font = QFont("Consolas", 11)
        font.setFixedPitch(True)
        self.setFont(font)
        self.setMarginsFont(font)
        
        # Encoding
        self.setUtf8(True)
        
        # Line numbers margin
        self.setMarginType(0, QsciScintilla.MarginType.NumberMargin)
        self.setMarginWidth(0, "00000")
        self.setMarginsForegroundColor(QColor("#888888"))
        self.setMarginsBackgroundColor(QColor("#1e1e1e"))
        
        # Folding margin
        self.setMarginType(1, QsciScintilla.MarginType.SymbolMargin)
        self.setMarginWidth(1, 15)
        self.setMarginSensitivity(1, True)
        self.setFolding(QsciScintilla.FoldStyle.BoxedTreeFoldStyle)
        self.setFoldMarginColors(QColor("#2d2d2d"), QColor("#2d2d2d"))
        
        # Indentation
        self.setIndentationsUseTabs(False)
        self.setTabWidth(4)
        self.setIndentationGuides(True)
        self.setAutoIndent(True)
        self.setBackspaceUnindents(True)
        self.setTabIndents(True)
        
        # Current line highlighting
        self.setCaretLineVisible(True)
        self.setCaretLineBackgroundColor(QColor("#2a2a2a"))
        self.setCaretForegroundColor(QColor("#ffffff"))
        self.setCaretWidth(2)
        
        # Edge mode (line length guide)
        self.setEdgeMode(QsciScintilla.EdgeMode.EdgeLine)
        self.setEdgeColumn(100)
        self.setEdgeColor(QColor("#3e3e3e"))
        
        # Brace matching
        self.setBraceMatching(QsciScintilla.BraceMatch.SloppyBraceMatch)
        self.setMatchedBraceBackgroundColor(QColor("#4a4a4a"))
        self.setMatchedBraceForegroundColor(QColor("#ffff00"))
        self.setUnmatchedBraceBackgroundColor(QColor("#803030"))
        self.setUnmatchedBraceForegroundColor(QColor("#ff0000"))
        
        # Auto-completion
        self.setAutoCompletionSource(QsciScintilla.AutoCompletionSource.AcsAll)
        self.setAutoCompletionThreshold(2)
        self.setAutoCompletionCaseSensitivity(False)
        self.setAutoCompletionReplaceWord(True)
        
        # Whitespace visibility
        self.setWhitespaceVisibility(QsciScintilla.WhitespaceVisibility.WsInvisible)
        
        # EOL visibility
        self.setEolVisibility(False)
        
        # Apply dark theme
        self.apply_dark_theme()
        
    def apply_dark_theme(self):
        """Apply VSCode-style dark theme"""
        
        # Editor colors
        self.setPaper(QColor("#1e1e1e"))
        self.setColor(QColor("#d4d4d4"))
        
        # Selection colors
        self.setSelectionBackgroundColor(QColor("#264f78"))
        self.setSelectionForegroundColor(QColor("#ffffff"))
        
        # Matched brace indicator colors (already set above)
        
        # Indentation guide color
        self.setIndentationGuidesBackgroundColor(QColor("#1e1e1e"))
        self.setIndentationGuidesForegroundColor(QColor("#3e3e3e"))
        
        # Whitespace color
        self.setWhitespaceForegroundColor(QColor("#555555"))
        
    def set_lexer(self, language='cpp'):
        """Set syntax highlighter for language"""
        
        if language.lower() in ['c', 'cpp', 'c++', 'cc', 'cxx']:
            lexer = QsciLexerCPP(self)
            self.configure_cpp_lexer(lexer)
        elif language.lower() in ['python', 'py']:
            lexer = QsciLexerPython(self)
            self.configure_python_lexer(lexer)
        else:
            return  # No lexer for this language
        
        self.setLexer(lexer)
        
    def configure_cpp_lexer(self, lexer):
        """Configure C++ lexer with dark theme colors"""
        
        # Default
        lexer.setDefaultPaper(QColor("#1e1e1e"))
        lexer.setDefaultColor(QColor("#d4d4d4"))
        
        # Keywords (if, for, while, etc.)
        lexer.setColor(QColor("#569cd6"), QsciLexerCPP.Keyword)
        lexer.setFont(QFont("Consolas", 11, QFont.Weight.Bold), QsciLexerCPP.Keyword)
        
        # Types (int, char, etc.)
        lexer.setColor(QColor("#4ec9b0"), QsciLexerCPP.KeywordSet2)
        
        # Strings
        lexer.setColor(QColor("#ce9178"), QsciLexerCPP.DoubleQuotedString)
        lexer.setColor(QColor("#ce9178"), QsciLexerCPP.SingleQuotedString)
        lexer.setColor(QColor("#ce9178"), QsciLexerCPP.RawString)
        
        # Comments
        lexer.setColor(QColor("#6a9955"), QsciLexerCPP.Comment)
        lexer.setColor(QColor("#6a9955"), QsciLexerCPP.CommentLine)
        lexer.setColor(QColor("#6a9955"), QsciLexerCPP.CommentDoc)
        
        # Numbers
        lexer.setColor(QColor("#b5cea8"), QsciLexerCPP.Number)
        
        # Operators
        lexer.setColor(QColor("#d4d4d4"), QsciLexerCPP.Operator)
        
        # Identifiers
        lexer.setColor(QColor("#9cdcfe"), QsciLexerCPP.Identifier)
        
        # Preprocessor
        lexer.setColor(QColor("#c586c0"), QsciLexerCPP.PreProcessor)
        
        # Functions
        lexer.setColor(QColor("#dcdcaa"), QsciLexerCPP.GlobalClass)
        
    def configure_python_lexer(self, lexer):
        """Configure Python lexer with dark theme"""
        
        lexer.setDefaultPaper(QColor("#1e1e1e"))
        lexer.setDefaultColor(QColor("#d4d4d4"))
        
        lexer.setColor(QColor("#569cd6"), QsciLexerPython.Keyword)
        lexer.setColor(QColor("#ce9178"), QsciLexerPython.DoubleQuotedString)
        lexer.setColor(QColor("#6a9955"), QsciLexerPython.Comment)
        lexer.setColor(QColor("#b5cea8"), QsciLexerPython.Number)
        
    def setup_signals(self):
        """Setup editor signals"""
        self.textChanged.connect(self.on_text_changed)
        self.cursorPositionChanged.connect(self.on_cursor_position_changed)
        
    def on_text_changed(self):
        """Handle text changes"""
        self.file_modified.emit(True)
        
    def on_cursor_position_changed(self, line, index):
        """Handle cursor position changes"""
        self.cursor_position_changed.emit(line + 1, index + 1)  # 1-indexed
        
    def load_file(self, filename):
        """Load file into editor"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            
            self.setText(content)
            self.filename = filename
            
            # Set appropriate lexer based on file extension
            if filename.endswith(('.c', '.h')):
                self.set_lexer('c')
            elif filename.endswith(('.cpp', '.cc', '.cxx', '.hpp')):
                self.set_lexer('cpp')
            elif filename.endswith('.py'):
                self.set_lexer('python')
            
            self.file_modified.emit(False)
            return True
            
        except Exception as e:
            return False
            
    def save_file(self, filename=None):
        """Save editor content to file"""
        if filename is None:
            filename = self.filename
        
        if filename is None:
            return False
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(self.text())
            
            self.filename = filename
            self.file_modified.emit(False)
            return True
            
        except Exception:
            return False
            
    def get_statistics(self):
        """Get code statistics"""
        text = self.text()
        
        return {
            'lines': self.lines(),
            'characters': len(text),
            'words': len(text.split()),
            'functions': self.count_functions(text),
            'comments': self.count_comments(text)
        }
        
    def count_functions(self, text):
        """Count function definitions"""
        # Simple regex for C/C++ functions
        pattern = r'\b\w+\s+\w+\s*\([^)]*\)\s*\{'
        return len(re.findall(pattern, text))
        
    def count_comments(self, text):
        """Count comment lines"""
        single_line = len(re.findall(r'//.*', text))
        multi_line = len(re.findall(r'/\*.*?\*/', text, re.DOTALL))
        return single_line + multi_line