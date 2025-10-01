"""
Anti-Debug Transformation
Inserts anti-debugging and anti-analysis techniques into LLVM IR
"""

import re
import random
from typing import List, Dict, Tuple

class AntiDebugTransformer:
    """Inserts anti-debugging techniques into LLVM IR"""
    
    def __init__(self, intensity: int = 3):
        self.intensity = intensity  # 1-5 scale
        self.techniques_applied = []
        self.checks_inserted = 0
        self.timing_checks = 0
        self.debugger_checks = 0
        self.vm_checks = 0
        
    def transform(self, ir_content: str) -> str:
        """
        Apply anti-debugging transformations
        
        Args:
            ir_content: LLVM IR code
            
        Returns:
            IR with anti-debug protections
        """
        result = ir_content
        
        # Apply different techniques based on intensity
        if self.intensity >= 1:
            result = self._insert_timing_checks(result)
            
        if self.intensity >= 2:
            result = self._insert_debugger_detection(result)
            
        if self.intensity >= 3:
            result = self._insert_vm_detection(result)
            result = self._insert_integrity_checks(result)
            
        if self.intensity >= 4:
            result = self._insert_anti_breakpoint(result)
            
        if self.intensity >= 5:
            result = self._insert_advanced_evasion(result)
            
        return result
    
    def _insert_timing_checks(self, ir_content: str) -> str:
        """Insert timing-based debugger detection"""
        
        # Find function definitions to inject timing checks
        func_pattern = r'(define\s+\w+\s+@\w+\([^)]*\)\s*{[^}]*entry:)'
        
        def add_timing_check(match):
            func_start = match.group(1)
            
            timing_check = f"""
  ; Anti-debug timing check
  %start_time = call i64 @llvm.readcyclecounter()
  %dummy_ops = alloca i32, align 4
  store i32 42, i32* %dummy_ops, align 4
  %val = load i32, i32* %dummy_ops, align 4
  %end_time = call i64 @llvm.readcyclecounter()
  %time_diff = sub i64 %end_time, %start_time
  %is_slow = icmp ugt i64 %time_diff, 10000
  br i1 %is_slow, label %debug_detected, label %normal_flow

debug_detected:
  call void @exit(i32 -1)
  unreachable

normal_flow:"""
            
            self.timing_checks += 1
            self.checks_inserted += 1
            self.techniques_applied.append("Timing Check")
            
            return func_start + timing_check
        
        result = re.sub(func_pattern, add_timing_check, ir_content, count=min(3, self.intensity))
        
        # Add required declarations
        if self.timing_checks > 0:
            declarations = """
declare i64 @llvm.readcyclecounter() nounwind readnone
declare void @exit(i32) noreturn
"""
            result = declarations + result
            
        return result
    
    def _insert_debugger_detection(self, ir_content: str) -> str:
        """Insert debugger presence detection"""
        
        func_pattern = r'(define\s+\w+\s+@main\([^)]*\)\s*{[^}]*entry:)'
        
        def add_debugger_check(match):
            func_start = match.group(1)
            
            debugger_check = f"""
  ; Anti-debug: Check for debugger presence
  %debug_flag = call i32 @IsDebuggerPresent()
  %is_debugged = icmp ne i32 %debug_flag, 0
  br i1 %is_debugged, label %anti_debug_exit, label %continue_exec

anti_debug_exit:
  call void @exit(i32 -1)
  unreachable

continue_exec:"""
            
            self.debugger_checks += 1
            self.checks_inserted += 1
            self.techniques_applied.append("Debugger Detection")
            
            return func_start + debugger_check
        
        result = re.sub(func_pattern, add_debugger_check, ir_content, count=1)
        
        # Add Windows API declaration
        if self.debugger_checks > 0:
            result = "declare i32 @IsDebuggerPresent() nounwind\n" + result
            
        return result
    
    def _insert_vm_detection(self, ir_content: str) -> str:
        """Insert virtual machine detection"""
        
        func_pattern = r'(define\s+\w+\s+@main\([^)]*\)\s*{[^}]*entry:)'
        
        def add_vm_check(match):
            func_start = match.group(1)
            
            vm_check = f"""
  ; Anti-VM: Check for virtual machine artifacts
  %vm_check1 = call i32 @check_vm_registry()
  %vm_check2 = call i32 @check_vm_processes()
  %vm_detected1 = icmp ne i32 %vm_check1, 0
  %vm_detected2 = icmp ne i32 %vm_check2, 0
  %vm_detected = or i1 %vm_detected1, %vm_detected2
  br i1 %vm_detected, label %vm_exit, label %vm_continue

vm_exit:
  call void @exit(i32 -2)
  unreachable

vm_continue:"""
            
            self.vm_checks += 1
            self.checks_inserted += 1
            self.techniques_applied.append("VM Detection")
            
            return func_start + vm_check
        
        result = re.sub(func_pattern, add_vm_check, ir_content, count=1)
        
        if self.vm_checks > 0:
            vm_declarations = """
declare i32 @check_vm_registry() nounwind
declare i32 @check_vm_processes() nounwind
"""
            result = vm_declarations + result
            
        return result
    
    def _insert_integrity_checks(self, ir_content: str) -> str:
        """Insert code integrity verification"""
        
        func_pattern = r'(define\s+\w+\s+@\w+\([^)]*\)\s*{[^}]*entry:)'
        
        def add_integrity_check(match):
            func_start = match.group(1)
            checksum = random.randint(1000000, 9999999)
            
            integrity_check = f"""
  ; Integrity check
  %expected_checksum = alloca i32, align 4
  store i32 {checksum}, i32* %expected_checksum, align 4
  %actual_checksum = call i32 @calculate_checksum()
  %expected = load i32, i32* %expected_checksum, align 4
  %integrity_ok = icmp eq i32 %actual_checksum, %expected
  br i1 %integrity_ok, label %integrity_pass, label %integrity_fail

integrity_fail:
  call void @exit(i32 -3)
  unreachable

integrity_pass:"""
            
            self.checks_inserted += 1
            self.techniques_applied.append("Integrity Check")
            
            return func_start + integrity_check
        
        result = re.sub(func_pattern, add_integrity_check, ir_content, count=2)
        
        if "Integrity Check" in self.techniques_applied:
            result = "declare i32 @calculate_checksum() nounwind\n" + result
            
        return result
    
    def _insert_anti_breakpoint(self, ir_content: str) -> str:
        """Insert anti-breakpoint techniques"""
        
        func_pattern = r'(define\s+\w+\s+@\w+\([^)]*\)\s*{[^}]*entry:)'
        
        def add_breakpoint_check(match):
            func_start = match.group(1)
            
            bp_check = f"""
  ; Anti-breakpoint check
  %bp_detected = call i32 @check_breakpoints()
  %has_bp = icmp ne i32 %bp_detected, 0
  br i1 %has_bp, label %bp_exit, label %bp_continue

bp_exit:
  call void @corrupt_execution()
  call void @exit(i32 -4)
  unreachable

bp_continue:"""
            
            self.checks_inserted += 1
            self.techniques_applied.append("Anti-Breakpoint")
            
            return func_start + bp_check
        
        result = re.sub(func_pattern, add_breakpoint_check, ir_content, count=1)
        
        if "Anti-Breakpoint" in self.techniques_applied:
            bp_declarations = """
declare i32 @check_breakpoints() nounwind
declare void @corrupt_execution() nounwind
"""
            result = bp_declarations + result
            
        return result
    
    def _insert_advanced_evasion(self, ir_content: str) -> str:
        """Insert advanced evasion techniques"""
        
        func_pattern = r'(define\s+\w+\s+@main\([^)]*\)\s*{[^}]*entry:)'
        
        def add_advanced_evasion(match):
            func_start = match.group(1)
            
            evasion_code = f"""
  ; Advanced evasion techniques
  %thread_check = call i32 @check_thread_context()
  %heap_check = call i32 @check_heap_flags()
  %peb_check = call i32 @check_peb_flags()
  
  %evasion1 = icmp ne i32 %thread_check, 0
  %evasion2 = icmp ne i32 %heap_check, 0
  %evasion3 = icmp ne i32 %peb_check, 0
  
  %evasion_temp = or i1 %evasion1, %evasion2
  %evasion_detected = or i1 %evasion_temp, %evasion3
  
  br i1 %evasion_detected, label %evasion_exit, label %evasion_continue

evasion_exit:
  call void @anti_analysis_routine()
  call void @exit(i32 -5)
  unreachable

evasion_continue:"""
            
            self.checks_inserted += 1
            self.techniques_applied.append("Advanced Evasion")
            
            return func_start + evasion_code
        
        result = re.sub(func_pattern, add_advanced_evasion, ir_content, count=1)
        
        if "Advanced Evasion" in self.techniques_applied:
            evasion_declarations = """
declare i32 @check_thread_context() nounwind
declare i32 @check_heap_flags() nounwind
declare i32 @check_peb_flags() nounwind
declare void @anti_analysis_routine() nounwind
"""
            result = evasion_declarations + result
            
        return result
    
    def get_stats(self) -> Dict:
        """Get anti-debugging statistics"""
        return {
            'intensity_level': self.intensity,
            'total_checks_inserted': self.checks_inserted,
            'timing_checks': self.timing_checks,
            'debugger_checks': self.debugger_checks,
            'vm_checks': self.vm_checks,
            'techniques_applied': list(set(self.techniques_applied)),
            'protection_coverage': len(set(self.techniques_applied))
        }