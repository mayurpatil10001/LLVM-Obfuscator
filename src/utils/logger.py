"""
Logging Utilities
Provides comprehensive logging for the obfuscator
"""

import logging
import sys
from pathlib import Path
from datetime import datetime
from typing import Optional

class ObfuscatorLogger:
    """Custom logger for obfuscator"""
    
    def __init__(self, name: str = 'llvm_obfuscator', log_dir: str = 'output/logs'):
        self.name = name
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        
        self.logger = self._setup_logger()
        
    def _setup_logger(self) -> logging.Logger:
        """Setup logger with file and console handlers"""
        
        logger = logging.getLogger(self.name)
        logger.setLevel(logging.DEBUG)
        
        # Remove existing handlers
        logger.handlers.clear()
        
        # Create formatters
        detailed_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        simple_formatter = logging.Formatter(
            '%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%H:%M:%S'
        )
        
        # File handler (detailed logging)
        log_file = self.log_dir / f'obfuscator_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log'
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(detailed_formatter)
        logger.addHandler(file_handler)
        
        # Console handler (simpler logging)
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(simple_formatter)
        logger.addHandler(console_handler)
        
        # Error file handler
        error_file = self.log_dir / f'errors_{datetime.now().strftime("%Y%m%d")}.log'
        error_handler = logging.FileHandler(error_file, encoding='utf-8')
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(detailed_formatter)
        logger.addHandler(error_handler)
        
        return logger
    
    def debug(self, message: str):
        """Log debug message"""
        self.logger.debug(message)
    
    def info(self, message: str):
        """Log info message"""
        self.logger.info(message)
    
    def warning(self, message: str):
        """Log warning message"""
        self.logger.warning(message)
    
    def error(self, message: str, exc_info: bool = False):
        """Log error message"""
        self.logger.error(message, exc_info=exc_info)
    
    def critical(self, message: str, exc_info: bool = False):
        """Log critical message"""
        self.logger.critical(message, exc_info=exc_info)
    
    def log_phase(self, phase_name: str):
        """Log start of a phase"""
        self.logger.info(f"{'='*60}")
        self.logger.info(f"Starting: {phase_name}")
        self.logger.info(f"{'='*60}")
    
    def log_completion(self, phase_name: str, duration: float):
        """Log phase completion"""
        self.logger.info(f"Completed: {phase_name} (Duration: {duration:.2f}s)")
    
    def log_metrics(self, metrics: dict):
        """Log metrics dictionary"""
        self.logger.info("Obfuscation Metrics:")
        for key, value in metrics.items():
            self.logger.info(f"  {key}: {value}")

def setup_logger(name: str = 'llvm_obfuscator', 
                log_dir: str = 'output/logs',
                level: int = logging.INFO) -> logging.Logger:
    """
    Quick logger setup function
    
    Args:
        name: Logger name
        log_dir: Directory for log files
        level: Logging level
        
    Returns:
        Configured logger
    """
    
    log_path = Path(log_dir)
    log_path.mkdir(parents=True, exist_ok=True)
    
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    if not logger.handlers:
        # File handler
        log_file = log_path / f'{name}.log'
        fh = logging.FileHandler(log_file)
        fh.setLevel(logging.DEBUG)
        
        # Console handler
        ch = logging.StreamHandler()
        ch.setLevel(level)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)
        
        logger.addHandler(fh)
        logger.addHandler(ch)
    
    return logger