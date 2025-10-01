"""
Control Flow Flattening
Transforms structured control flow into dispatcher-based flow
"""

import re
import random
from typing import Dict, List, Tuple

class ControlFlowFlattener:
    """Flattens control flow using dispatcher pattern"""
    
    def __init__(self, iterations: int = 2):
        self.iterations = iterations
        self.functions_flattened = 0
        
    def flatten(self, ir_content: str) -> str:
        """
        Apply control flow flattening
        
        Args:
            ir_content: LLVM IR code
            
        Returns:
            Flattened IR
        """
        
        for _ in range(self.iterations):
            functions = self._extract_functions(ir_content)
            
            for func_name, func_body in functions.items():
                flattened = self._flatten_function(func_body)
                ir_content = ir_content.replace(func_body, flattened)
                self.functions_flattened += 1
        
        return ir_content
    
    def _extract_functions(self, ir_content: str) -> Dict[str, str]:
        """Extract function bodies"""
        functions = {}
        pattern = r'(define\s+\w+\s+@(\w+)\s*\([^)]*\)[^{]*\{(?:[^}]|\}(?!\s*(?:define|$)))*\})'
        
        for match in re.finditer(pattern, ir_content, re.DOTALL):
            functions[match.group(2)] = match.group(1)
        
        return functions
    
    def _flatten_function(self, func_body: str) -> str:
        """
        Flatten a single function's control flow
        
        Transforms:
        if (condition) { A } else { B }
        
        Into:
        switch (state) {
            case 0: if (condition) state = 1; else state = 2;
            case 1: A; state = 3;
            case 2: B; state = 3;
            case 3: return;
        }
        """
        
        # Extract basic blocks
        blocks = self._extract_basic_blocks(func_body)
        
        if len(blocks) < 2:
            return func_body  # Too simple to flatten
        
        # Create dispatcher variable
        dispatcher_code = self._create_dispatcher(blocks)
        
        # Insert dispatcher at function start
        func_start = func_body.find('{') + 1
        modified = (func_body[:func_start] + '\n' + 
                   dispatcher_code + '\n' + 
                   func_body[func_start:])
        
        return modified
    
    def _extract_basic_blocks(self, func_body: str) -> List[str]:
        """Extract basic blocks from function"""
        # Find all labels and their content
        label_pattern = r'(\w+):\s*\n((?:(?!\w+:).)*)'
        blocks = re.findall(label_pattern, func_body, re.DOTALL)
        return blocks
    
    def _create_dispatcher(self, blocks: List[Tuple[str, str]]) -> str:
        """Create switch-based dispatcher"""
        
        dispatcher = """  ; Control Flow Dispatcher
  %dispatcher_state = alloca i32, align 4
  store i32 0, i32* %dispatcher_state, align 4
  br label %dispatcher_loop

dispatcher_loop:
  %state = load i32, i32* %dispatcher_state, align 4
  switch i32 %state, label %dispatcher_exit [
"""
        
        for idx, (label, _) in enumerate(blocks):
            dispatcher += f"    i32 {idx}, label %dispatcher_case_{idx}\n"
        
        dispatcher += "  ]\n\n"
        
        # Create cases
        for idx, (label, code) in enumerate(blocks):
            dispatcher += f"""dispatcher_case_{idx}:
  ; Original label: {label}
  {code.strip()}
  %next_state_{idx} = add i32 %state, 1
  store i32 %next_state_{idx}, i32* %dispatcher_state, align 4
  br label %dispatcher_loop

"""
        
        dispatcher += "dispatcher_exit:\n  ret void\n"
        
        return dispatcher
    
    def get_stats(self) -> Dict:
        """Get flattening statistics"""
        return {
            'functions_flattened': self.functions_flattened,
            'iterations': self.iterations
        }