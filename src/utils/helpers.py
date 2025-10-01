"""
Helper Functions
Utility functions used throughout the obfuscator
"""

import os
import sys
import hashlib
import subprocess
from pathlib import Path
from typing import Optional, List, Tuple
import platform

def get_file_hash(file_path: str, algorithm: str = 'sha256') -> str:
    """
    Calculate file hash
    
    Args:
        file_path: Path to file
        algorithm: Hash algorithm (md5, sha1, sha256)
        
    Returns:
        Hex digest of hash
    """
    hash_obj = hashlib.new(algorithm)
    
    with open(file_path, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b''):
            hash_obj.update(chunk)
    
    return hash_obj.hexdigest()

def get_file_size_human(file_path: str) -> str:
    """
    Get human-readable file size
    
    Args:
        file_path: Path to file
        
    Returns:
        Human-readable size (e.g., "1.5 MB")
    """
    size = os.path.getsize(file_path)
    
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size < 1024.0:
            return f"{size:.2f} {unit}"
        size /= 1024.0
    
    return f"{size:.2f} PB"

def ensure_directory(path: str) -> Path:
    """
    Ensure directory exists, create if not
    
    Args:
        path: Directory path
        
    Returns:
        Path object
    """
    dir_path = Path(path)
    dir_path.mkdir(parents=True, exist_ok=True)
    return dir_path

def find_llvm_tool(tool_name: str) -> Optional[str]:
    """
    Find LLVM tool executable
    
    Args:
        tool_name: Name of tool (e.g., 'clang', 'llc')
        
    Returns:
        Path to tool or None
    """
    # Check common locations
    if platform.system() == 'Windows':
        tool_name += '.exe'
        search_paths = [
            'C:\\Program Files\\LLVM\\bin',
            'C:\\msys64\\mingw64\\bin',
            'C:\\llvm\\bin'
        ]
    else:
        search_paths = [
            '/usr/bin',
            '/usr/local/bin',
            '/opt/llvm/bin'
        ]
    
    # Check search paths
    for path in search_paths:
        tool_path = os.path.join(path, tool_name)
        if os.path.exists(tool_path):
            return tool_path
    
    # Check system PATH
    result = subprocess.run(
        ['which' if platform.system() != 'Windows' else 'where', tool_name],
        capture_output=True,
        text=True
    )
    
    if result.returncode == 0:
        return result.stdout.strip().split('\n')[0]
    
    return None

def validate_source_file(file_path: str) -> Tuple[bool, str]:
    """
    Validate source file
    
    Args:
        file_path: Path to source file
        
    Returns:
        (is_valid, error_message)
    """
    path = Path(file_path)
    
    if not path.exists():
        return False, f"File not found: {file_path}"
    
    if not path.is_file():
        return False, f"Not a file: {file_path}"
    
    valid_extensions = ['.c', '.cpp', '.cc', '.cxx', '.h', '.hpp']
    if path.suffix.lower() not in valid_extensions:
        return False, f"Invalid file type. Expected C/C++ source file"
    
    # Check if file is readable
    try:
        with open(file_path, 'r') as f:
            f.read(1)
    except Exception as e:
        return False, f"Cannot read file: {str(e)}"
    
    return True, ""

def run_command(cmd: List[str], timeout: int = 300) -> Tuple[int, str, str]:
    """
    Run command and capture output
    
    Args:
        cmd: Command and arguments as list
        timeout: Timeout in seconds
        
    Returns:
        (return_code, stdout, stderr)
    """
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        return result.returncode, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return -1, "", "Command timeout"
    except Exception as e:
        return -1, "", str(e)

def get_system_info() -> dict:
    """Get system information"""
    return {
        'platform': platform.system(),
        'platform_release': platform.release(),
        'platform_version': platform.version(),
        'architecture': platform.machine(),
        'processor': platform.processor(),
        'python_version': platform.python_version()
    }

def format_duration(seconds: float) -> str:
    """
    Format duration in human-readable format
    
    Args:
        seconds: Duration in seconds
        
    Returns:
        Formatted string (e.g., "2m 34s")
    """
    if seconds < 60:
        return f"{seconds:.1f}s"
    elif seconds < 3600:
        minutes = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{minutes}m {secs}s"
    else:
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        return f"{hours}h {minutes}m"

def count_lines_of_code(file_path: str) -> int:
    """
    Count lines of code in file
    
    Args:
        file_path: Path to source file
        
    Returns:
        Number of lines
    """
    try:
        with open(file_path, 'r') as f:
            return sum(1 for _ in f)
    except:
        return 0

def generate_random_string(length: int = 16, charset: str = 'alphanumeric') -> str:
    """
    Generate random string
    
    Args:
        length: Length of string
        charset: 'alphanumeric', 'alpha', 'numeric', 'hex'
        
    Returns:
        Random string
    """
    import random
    import string
    
    if charset == 'alphanumeric':
        chars = string.ascii_letters + string.digits
    elif charset == 'alpha':
        chars = string.ascii_letters
    elif charset == 'numeric':
        chars = string.digits
    elif charset == 'hex':
        chars = string.hexdigits.lower()
    else:
        chars = string.ascii_letters + string.digits
    
    return ''.join(random.choices(chars, k=length))

def safe_delete_file(file_path: str) -> bool:
    """
    Safely delete file
    
    Args:
        file_path: Path to file
        
    Returns:
        True if deleted successfully
    """
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            return True
        return False
    except Exception:
        return False

def compare_files(file1: str, file2: str) -> dict:
    """
    Compare two files
    
    Args:
        file1: First file path
        file2: Second file path
        
    Returns:
        Comparison results dictionary
    """
    result = {
        'size_diff': 0,
        'size_diff_percent': 0.0,
        'hash_match': False,
        'lines_diff': 0
    }
    
    if not (os.path.exists(file1) and os.path.exists(file2)):
        return result
    
    # Size comparison
    size1 = os.path.getsize(file1)
    size2 = os.path.getsize(file2)
    result['size_diff'] = size2 - size1
    result['size_diff_percent'] = ((size2 - size1) / size1 * 100) if size1 > 0 else 0
    
    # Hash comparison
    hash1 = get_file_hash(file1)
    hash2 = get_file_hash(file2)
    result['hash_match'] = (hash1 == hash2)
    
    # Line count comparison
    lines1 = count_lines_of_code(file1)
    lines2 = count_lines_of_code(file2)
    result['lines_diff'] = lines2 - lines1
    
    return result

def get_temp_directory() -> Path:
    """Get temporary directory for obfuscator"""
    import tempfile
    temp_dir = Path(tempfile.gettempdir()) / 'llvm_obfuscator'
    temp_dir.mkdir(exist_ok=True)
    return temp_dir

def cleanup_temp_files(temp_dir: Optional[str] = None):
    """
    Clean up temporary files
    
    Args:
        temp_dir: Temporary directory to clean
    """
    import shutil
    
    if temp_dir is None:
        temp_dir = get_temp_directory()
    
    try:
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
    except Exception:
        pass

def is_valid_ir(ir_content: str) -> bool:
    """
    Check if string is valid LLVM IR
    
    Args:
        ir_content: LLVM IR code
        
    Returns:
        True if appears to be valid IR
    """
    # Basic checks
    required_patterns = [
        'define',
        'ret',
        '@'
    ]
    
    for pattern in required_patterns:
        if pattern not in ir_content:
            return False
    
    return True

def extract_functions_from_ir(ir_content: str) -> List[str]:
    """
    Extract function names from LLVM IR
    
    Args:
        ir_content: LLVM IR code
        
    Returns:
        List of function names
    """
    import re
    
    pattern = r'define\s+\w+\s+@(\w+)\s*\('
    matches = re.findall(pattern, ir_content)
    
    return matches

def get_config_template() -> dict:
    """Get default configuration template"""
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
        'function_splitting': False,
        'variable_renaming': True,
        'constant_obfuscation': True,
        'call_indirection': False,
        'max_obfuscation_cycles': 3
    }