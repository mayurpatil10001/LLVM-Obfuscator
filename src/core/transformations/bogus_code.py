"""
Bogus Code Generation
Inserts dead/unreachable code blocks to increase complexity
"""

import re
import random
import string
from typing import List, Dict

class BogusCodeGenerator:
    """Generates and inserts bogus (dead) code"""
    
    def __init__(self, percentage: int = 30):
        self.percentage = percentage
        self.blocks_added = 0
        self.fake_loops_added = 0
        
    def insert_bogus_code(self, ir_content: str) -> str:
        """
        Insert bogus code blocks
        
        Args:
            ir_content: LLVM IR code
            
        Returns:
            IR with bogus code
        """
        
        # Find all functions
        functions = self._extract_functions(ir_content)
        
        for func_name, func_body in functions.items():
            # Calculate number of bogus blocks to add
            original_blocks = len(re.findall(r'\n\w+:', func_body))
            bogus_count = max(1, int(original_blocks * self.percentage / 100))
            
            # Insert bogus code
            modified = self._insert_into_function(func_body, bogus_count)
            ir_content = ir_content.replace(func_body, modified)
        
        return ir_content
    
    def _extract_functions(self, ir_content: str) -> Dict[str, str]:
        """Extract function definitions"""
        functions = {}
        
        pattern = r'(define\s+\w+\s+@(\w+)\s*\([^)]*\)[^{]*\{(?:[^}]|\}(?!\s*(?:define|$)))*\})'
        
        for match in re.finditer(pattern, ir_content, re.DOTALL):
            func_body = match.group(1)
            func_name = match.group(2)
            functions[func_name] = func_body
        
        return functions
    
    def _insert_into_function(self, func_body: str, count: int) -> str:
        """Insert bogus blocks into function"""
        
        # Find the end of the function (before closing brace)
        closing_brace = func_body.rfind('}')
        
        if closing_brace == -1:
            return func_body
        
        # Generate bogus blocks
        bogus_blocks = []
        for i in range(count):
            block_type = random.choice([
                self._generate_arithmetic_block,
                self._generate_loop_block,
                self._generate_memory_block,
                self._generate_conditional_block
            ])
            
            bogus_blocks.append(block_type(i))
        
        # Insert before closing brace
        bogus_code = '\n\n' + '\n\n'.join(bogus_blocks) + '\n'
        result = func_body[:closing_brace] + bogus_code + func_body[closing_brace:]
        
        return result
    
    def _generate_arithmetic_block(self, index: int) -> str:
        """Generate bogus arithmetic computations"""
        self.blocks_added += 1
        
        block_name = self._random_name()
        
        block = f"""{block_name}:
  ; Bogus arithmetic block {index}
  %bogus_{index}_1 = add i32 42, 17
  %bogus_{index}_2 = mul i32 %bogus_{index}_1, 3
  %bogus_{index}_3 = sub i32 %bogus_{index}_2, 9
  %bogus_{index}_4 = sdiv i32 %bogus_{index}_3, 2
  %bogus_{index}_5 = srem i32 %bogus_{index}_4, 7
  %bogus_{index}_6 = xor i32 %bogus_{index}_5, 255
  %bogus_{index}_7 = and i32 %bogus_{index}_6, 127
  br label %{block_name}_exit

{block_name}_exit:
  unreachable"""
        
        return block
    
    def _generate_loop_block(self, index: int) -> str:
        """Generate fake loop that never executes"""
        self.blocks_added += 1
        self.fake_loops_added += 1
        
        block_name = self._random_name()
        
        block = f"""{block_name}:
  ; Bogus loop block {index}
  %loop_{index}_i = alloca i32, align 4
  store i32 0, i32* %loop_{index}_i, align 4
  br label %{block_name}_loop_header

{block_name}_loop_header:
  %loop_{index}_val = load i32, i32* %loop_{index}_i, align 4
  %loop_{index}_cmp = icmp slt i32 %loop_{index}_val, 10
  br i1 %loop_{index}_cmp, label %{block_name}_loop_body, label %{block_name}_loop_end

{block_name}_loop_body:
  %loop_{index}_mul = mul i32 %loop_{index}_val, 2
  %loop_{index}_add = add i32 %loop_{index}_mul, 1
  %loop_{index}_next = add i32 %loop_{index}_val, 1
  store i32 %loop_{index}_next, i32* %loop_{index}_i, align 4
  br label %{block_name}_loop_header

{block_name}_loop_end:
  unreachable"""
        
        return block
    
    def _generate_memory_block(self, index: int) -> str:
        """Generate bogus memory operations"""
        self.blocks_added += 1
        
        block_name = self._random_name()
        
        block = f"""{block_name}:
  ; Bogus memory operations {index}
  %mem_{index}_ptr = alloca [10 x i32], align 4
  %mem_{index}_base = getelementptr inbounds [10 x i32], [10 x i32]* %mem_{index}_ptr, i32 0, i32 0
  store i32 100, i32* %mem_{index}_base, align 4
  %mem_{index}_elem1 = getelementptr inbounds [10 x i32], [10 x i32]* %mem_{index}_ptr, i32 0, i32 1
  store i32 200, i32* %mem_{index}_elem1, align 4
  %mem_{index}_elem2 = getelementptr inbounds [10 x i32], [10 x i32]* %mem_{index}_ptr, i32 0, i32 2
  store i32 300, i32* %mem_{index}_elem2, align 4
  %mem_{index}_load1 = load i32, i32* %mem_{index}_base, align 4
  %mem_{index}_load2 = load i32, i32* %mem_{index}_elem1, align 4
  %mem_{index}_sum = add i32 %mem_{index}_load1, %mem_{index}_load2
  br label %{block_name}_term

{block_name}_term:
  unreachable"""
        
        return block
    
    def _generate_conditional_block(self, index: int) -> str:
        """Generate bogus conditional branches"""
        self.blocks_added += 1
        
        block_name = self._random_name()
        
        block = f"""{block_name}:
  ; Bogus conditional block {index}
  %cond_{index}_val1 = add i32 15, 27
  %cond_{index}_val2 = sub i32 100, 58
  %cond_{index}_cmp = icmp sgt i32 %cond_{index}_val1, %cond_{index}_val2
  br i1 %cond_{index}_cmp, label %{block_name}_then, label %{block_name}_else

{block_name}_then:
  %then_{index}_result = mul i32 %cond_{index}_val1, 2
  %then_{index}_shifted = shl i32 %then_{index}_result, 1
  br label %{block_name}_merge

{block_name}_else:
  %else_{index}_result = add i32 %cond_{index}_val2, 10
  %else_{index}_masked = and i32 %else_{index}_result, 255
  br label %{block_name}_merge

{block_name}_merge:
  %merge_{index}_phi = phi i32 [ %then_{index}_shifted, %{block_name}_then ], [ %else_{index}_masked, %{block_name}_else ]
  unreachable"""
        
        return block
    
    def _generate_complex_computation(self, index: int) -> str:
        """Generate complex but meaningless computation"""
        self.blocks_added += 1
        
        block_name = self._random_name()
        
        block = f"""{block_name}:
  ; Complex bogus computation {index}
  %comp_{index}_a = add i32 123, 456
  %comp_{index}_b = mul i32 %comp_{index}_a, 789
  %comp_{index}_c = sdiv i32 %comp_{index}_b, 3
  %comp_{index}_d = shl i32 %comp_{index}_c, 2
  %comp_{index}_e = lshr i32 %comp_{index}_d, 1
  %comp_{index}_f = xor i32 %comp_{index}_e, 0xDEADBEEF
  %comp_{index}_g = and i32 %comp_{index}_f, 0xFFFF
  %comp_{index}_h = or i32 %comp_{index}_g, 0x8000
  %comp_{index}_result = sub i32 %comp_{index}_h, 42
  br label %{block_name}_dead

{block_name}_dead:
  unreachable"""
        
        return block
    
    def _generate_function_call_block(self, index: int) -> str:
        """Generate bogus function calls"""
        self.blocks_added += 1
        
        block_name = self._random_name()
        
        block = f"""{block_name}:
  ; Bogus function call simulation {index}
  %call_{index}_arg1 = add i32 10, 20
  %call_{index}_arg2 = mul i32 %call_{index}_arg1, 2
  %call_{index}_result = add i32 %call_{index}_arg2, 100
  ; Simulated call result processing
  %call_{index}_processed = shl i32 %call_{index}_result, 1
  br label %{block_name}_ret

{block_name}_ret:
  unreachable"""
        
        return block
    
    def _generate_string_operation_block(self, index: int) -> str:
        """Generate bogus string-like operations"""
        self.blocks_added += 1
        
        block_name = self._random_name()
        
        block = f"""{block_name}:
  ; Bogus string operations {index}
  %str_{index}_array = alloca [20 x i8], align 1
  %str_{index}_ptr = getelementptr inbounds [20 x i8], [20 x i8]* %str_{index}_array, i32 0, i32 0
  store i8 72, i8* %str_{index}_ptr, align 1
  %str_{index}_ptr1 = getelementptr inbounds [20 x i8], [20 x i8]* %str_{index}_array, i32 0, i32 1
  store i8 101, i8* %str_{index}_ptr1, align 1
  %str_{index}_ptr2 = getelementptr inbounds [20 x i8], [20 x i8]* %str_{index}_array, i32 0, i32 2
  store i8 108, i8* %str_{index}_ptr2, align 1
  br label %{block_name}_done

{block_name}_done:
  unreachable"""
        
        return block
    
    def _random_name(self, length: int = 12) -> str:
        """Generate random block name"""
        chars = string.ascii_lowercase + string.digits
        name = 'bogus_' + ''.join(random.choices(chars, k=length))
        return name
    
    def get_stats(self) -> Dict:
        """Get bogus code statistics"""
        return {
            'blocks_added': self.blocks_added,
            'fake_loops_added': self.fake_loops_added,
            'percentage': self.percentage
        }