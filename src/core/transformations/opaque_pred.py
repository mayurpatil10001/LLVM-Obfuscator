"""
Opaque Predicates
Inserts always-true or always-false conditions
"""

import re
import random
from typing import List

class OpaquePredicateInserter:
    """Inserts opaque predicates into code"""
    
    def __init__(self, density: int = 3):
        self.density = density  # Predicates per function
        self.predicates_added = 0
        
    def insert(self, ir_content: str) -> str:
        """
        Insert opaque predicates
        
        Args:
            ir_content: LLVM IR code
            
        Returns:
            IR with opaque predicates
        """
        
        functions = self._extract_functions(ir_content)
        
        for func_name, func_body in functions.items():
            modified = self._insert_into_function(func_body, self.density)
            ir_content = ir_content.replace(func_body, modified)
        
        return ir_content
    
    def _extract_functions(self, ir_content: str) -> dict:
        """Extract functions"""
        functions = {}
        pattern = r'(define\s+\w+\s+@(\w+)\s*\([^)]*\)[^{]*\{(?:[^}]|\}(?!\s*(?:define|$)))*\})'
        
        for match in re.finditer(pattern, ir_content, re.DOTALL):
            functions[match.group(2)] = match.group(1)
        
        return functions
    
    def _insert_into_function(self, func_body: str, count: int) -> str:
        """Insert predicates into function"""
        
        # Find insertion points (before 'br' instructions)
        br_pattern = r'(\s+br\s+(?:label|i1))'
        branches = list(re.finditer(br_pattern, func_body))
        
        if not branches:
            return func_body
        
        # Insert predicates
        offset = 0
        for _ in range(min(count, len(branches))):
            if not branches:
                break
                
            branch = random.choice(branches)
            branches.remove(branch)
            
            predicate = self._generate_opaque_predicate(self.predicates_added)
            insert_pos = branch.start() + offset
            
            func_body = (func_body[:insert_pos] + '\n' + predicate + '\n' + 
                        func_body[insert_pos:])
            
            offset += len(predicate) + 2
            self.predicates_added += 1
        
        return func_body
    
    def _generate_opaque_predicate(self, index: int) -> str:
        """Generate an opaque predicate"""
        
        predicates = [
            self._always_true_squared,
            self._always_true_bitwise,
            self._always_true_modulo,
            self._always_false_impossible
        ]
        
        generator = random.choice(predicates)
        return generator(index)
    
    def _always_true_squared(self, index: int) -> str:
        """x² >= 0 (always true)"""
        return f"""  ; Opaque Predicate {index}: x² >= 0
  %opaque_{index}_x = add i32 42, 17
  %opaque_{index}_squared = mul i32 %opaque_{index}_x, %opaque_{index}_x
  %opaque_{index}_cmp = icmp sge i32 %opaque_{index}_squared, 0
  %opaque_{index}_dummy = select i1 %opaque_{index}_cmp, i32 1, i32 0"""
    
    def _always_true_bitwise(self, index: int) -> str:
        """(x | 1) != 0 (always true for any x)"""
        return f"""  ; Opaque Predicate {index}: (x | 1) != 0
  %opaque_{index}_val = add i32 123, 456
  %opaque_{index}_or = or i32 %opaque_{index}_val, 1
  %opaque_{index}_cmp = icmp ne i32 %opaque_{index}_or, 0
  %opaque_{index}_dummy = select i1 %opaque_{index}_cmp, i32 1, i32 0"""
    
    def _always_true_modulo(self, index: int) -> str:
        """2x mod 2 == 0 (always true)"""
        return f"""  ; Opaque Predicate {index}: 2x mod 2 == 0
  %opaque_{index}_x = add i32 789, 321
  %opaque_{index}_mul = mul i32 %opaque_{index}_x, 2
  %opaque_{index}_mod = srem i32 %opaque_{index}_mul, 2
  %opaque_{index}_cmp = icmp eq i32 %opaque_{index}_mod, 0
  %opaque_{index}_dummy = select i1 %opaque_{index}_cmp, i32 1, i32 0"""
    
    def _always_false_impossible(self, index: int) -> str:
        """x == x + 1 (always false)"""
        return f"""  ; Opaque Predicate {index}: x == x + 1 (always false)
  %opaque_{index}_val = add i32 555, 333
  %opaque_{index}_plus1 = add i32 %opaque_{index}_val, 1
  %opaque_{index}_cmp = icmp eq i32 %opaque_{index}_val, %opaque_{index}_plus1
  %opaque_{index}_dummy = select i1 %opaque_{index}_cmp, i32 0, i32 1"""
    
    def get_stats(self) -> dict:
        """Get statistics"""
        return {
            'opaque_predicates_added': self.predicates_added,
            'density_per_function': self.density
        }