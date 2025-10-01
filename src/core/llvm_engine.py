"""
LLVM Engine - Core compiler infrastructure integration
Handles LLVM IR generation, optimization, and binary compilation
"""

import subprocess
import tempfile
import os
import platform
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import json
import hashlib

class LLVMEngine:
    """Core LLVM compilation and IR manipulation engine"""
    
    def __init__(self):
        self.llvm_bin_path = self._find_llvm()
        self.temp_dir = tempfile.mkdtemp(prefix="llvm_obf_")
        self.compilation_stats = {
            'ir_size': 0,
            'optimizations_applied': [],
            'compilation_time': 0,
            'target_platform': platform.system()
        }
        
    def _find_llvm(self) -> str:
        """Locate LLVM installation"""
        possible_paths = [
            '/usr/bin',
            '/usr/local/bin',
            'C:\\Program Files\\LLVM\\bin',
            'C:\\msys64\\mingw64\\bin'
        ]
        
        for path in possible_paths:
            if os.path.exists(os.path.join(path, 'clang')):
                return path
        
        # Try system PATH
        result = subprocess.run(['which', 'clang'], capture_output=True, text=True)
        if result.returncode == 0:
            return str(Path(result.stdout.strip()).parent)
        
        raise RuntimeError("LLVM/Clang not found. Install LLVM toolkit.")
    
    def compile_to_ir(self, source_file: str, language: str = 'c') -> Tuple[str, Dict]:
        """
        Compile source code to LLVM IR
        
        Args:
            source_file: Path to C/C++ source
            language: 'c' or 'c++'
            
        Returns:
            (IR file path, compilation info)
        """
        compiler = 'clang' if language == 'c' else 'clang++'
        compiler_path = os.path.join(self.llvm_bin_path, compiler)
        
        ir_file = os.path.join(self.temp_dir, 'output.ll')
        
        # Compile to LLVM IR with optimization disabled for better obfuscation
        cmd = [
            compiler_path,
            '-S',                    # Generate assembly
            '-emit-llvm',            # Output LLVM IR
            '-O0',                   # No optimization (we'll do custom)
            '-g0',                   # No debug info
            '-fno-discard-value-names',  # Keep variable names for transformation
            source_file,
            '-o', ir_file
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            raise RuntimeError(f"Compilation failed: {result.stderr}")
        
        # Read IR and get stats
        with open(ir_file, 'r') as f:
            ir_content = f.read()
        
        self.compilation_stats['ir_size'] = len(ir_content)
        self.compilation_stats['original_hash'] = hashlib.sha256(
            ir_content.encode()
        ).hexdigest()[:16]
        
        return ir_file, self.compilation_stats
    
    def apply_llvm_passes(self, ir_file: str, passes: List[str]) -> str:
        """
        Apply LLVM optimization/transformation passes
        
        Args:
            ir_file: Input IR file
            passes: List of pass names
            
        Returns:
            Path to transformed IR
        """
        opt_path = os.path.join(self.llvm_bin_path, 'opt')
        output_file = os.path.join(self.temp_dir, 'optimized.ll')
        
        pass_args = []
        for pass_name in passes:
            pass_args.extend(['-passes', pass_name])
        
        cmd = [opt_path, '-S'] + pass_args + [ir_file, '-o', output_file]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            raise RuntimeError(f"LLVM pass failed: {result.stderr}")
        
        self.compilation_stats['optimizations_applied'].extend(passes)
        
        return output_file
    
    def ir_to_bitcode(self, ir_file: str) -> str:
        """Convert LLVM IR to bitcode"""
        llvm_as = os.path.join(self.llvm_bin_path, 'llvm-as')
        bc_file = os.path.join(self.temp_dir, 'output.bc')
        
        cmd = [llvm_as, ir_file, '-o', bc_file]
        subprocess.run(cmd, check=True, capture_output=True)
        
        return bc_file
    
    def compile_to_object(self, ir_file: str, target_os: str = None) -> str:
        """
        Compile IR to object file
        
        Args:
            ir_file: LLVM IR file
            target_os: 'windows' or 'linux' (auto-detect if None)
            
        Returns:
            Path to object file
        """
        llc_path = os.path.join(self.llvm_bin_path, 'llc')
        
        if target_os is None:
            target_os = 'windows' if platform.system() == 'Windows' else 'linux'
        
        obj_ext = '.obj' if target_os == 'windows' else '.o'
        obj_file = os.path.join(self.temp_dir, f'output{obj_ext}')
        
        # Set target triple
        triple = 'x86_64-pc-windows-msvc' if target_os == 'windows' else 'x86_64-pc-linux-gnu'
        
        cmd = [
            llc_path,
            '-filetype=obj',
            f'-mtriple={triple}',
            ir_file,
            '-o', obj_file
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            raise RuntimeError(f"Object generation failed: {result.stderr}")
        
        return obj_file
    
    def link_executable(self, obj_file: str, output_path: str, target_os: str = None) -> str:
        """
        Link object file to executable
        
        Args:
            obj_file: Object file path
            output_path: Output executable path
            target_os: Target operating system
            
        Returns:
            Path to executable
        """
        if target_os is None:
            target_os = 'windows' if platform.system() == 'Windows' else 'linux'
        
        if target_os == 'windows':
            # Use lld-link for Windows
            linker = os.path.join(self.llvm_bin_path, 'lld-link')
            cmd = [
                linker,
                obj_file,
                '/OUT:' + output_path,
                '/SUBSYSTEM:CONSOLE',
                '/ENTRY:mainCRTStartup'
            ]
        else:
            # Use ld or clang for Linux
            linker = os.path.join(self.llvm_bin_path, 'clang')
            cmd = [linker, obj_file, '-o', output_path]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            # Fallback to system compiler
            if target_os == 'linux':
                subprocess.run(['gcc', obj_file, '-o', output_path], check=True)
            else:
                raise RuntimeError(f"Linking failed: {result.stderr}")
        
        return output_path
    
    def read_ir(self, ir_file: str) -> str:
        """Read LLVM IR file content"""
        with open(ir_file, 'r') as f:
            return f.read()
    
    def write_ir(self, ir_content: str, output_file: str = None) -> str:
        """Write LLVM IR content to file"""
        if output_file is None:
            output_file = os.path.join(self.temp_dir, 'modified.ll')
        
        with open(output_file, 'w') as f:
            f.write(ir_content)
        
        return output_file
    
    def cleanup(self):
        """Clean up temporary files"""
        import shutil
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)
    
    def get_stats(self) -> Dict:
        """Get compilation statistics"""
        return self.compilation_stats.copy()