"""
String Encryption
Encrypts string literals with XOR and runtime decryption
"""

import re
import random
from typing import List, Tuple

class StringEncryptor:
    """Encrypts string literals in IR"""
    
    def __init__(self, key_rotation: bool = True):
        self.key_rotation = key_rotation
        self.strings_encrypted = 0
        self.keys_used = []
        
    def encrypt(self, ir_content: str) -> str:
        """
        Encrypt all string literals
        
        Args:
            ir_content: LLVM IR code
            
        Returns:
            IR with encrypted strings
        """
        
        # Find all string constants
        string_pattern = r'@\.str(?:\.(\d+))?\s*=\s*private\s+unnamed_addr\s+constant\s+\[(\d+)\s+x\s+i8\]\s+c"([^"]*)"'
        
        def replace_string(match):
            str_id = match.group(1) or '0'
            str_len = int(match.group(2))
            str_content = match.group(3)
            
            # Decrypt the escape sequences
            actual_str = self._decode_llvm_string(str_content)
            
            # Generate encryption key
            if self.key_rotation:
                key = random.randint(1, 255)
            else:
                key = 42  # Fixed key
            
            self.keys_used.append(key)
            
            # Encrypt
            encrypted = [ord(c) ^ key for c in actual_str]
            
            # Generate encrypted array
            encrypted_str = ', '.join([f'i8 {b}' for b in encrypted])
            
            # Generate decryption stub
            decryption_code = self._generate_decryption_stub(
                str_id, str_len, key
            )
            
            self.strings_encrypted += 1
            
            # Return encrypted constant + decryption function
            return (f"@.str.{str_id}.enc = private unnamed_addr constant "
                   f"[{str_len} x i8] [{encrypted_str}]\n"
                   f"{decryption_code}")
        
        result = re.sub(string_pattern, replace_string, ir_content)
        
        return result
    
    def _decode_llvm_string(self, llvm_str: str) -> str:
        """Decode LLVM string escapes"""
        # Handle \00, \0A, etc.
        result = llvm_str.replace('\\00', '\x00')
        result = result.replace('\\0A', '\n')
        result = result.replace('\\0D', '\r')
        result = result.replace('\\09', '\t')
        return result
    
    def _generate_decryption_stub(self, str_id: str, length: int, key: int) -> str:
        """Generate runtime decryption function"""
        
        stub = f"""
define private void @decrypt_string_{str_id}(i8* %dest) {{
entry:
  %key = alloca i32, align 4
  store i32 {key}, i32* %key, align 4
  %i = alloca i32, align 4
  store i32 0, i32* %i, align 4
  br label %loop

loop:
  %idx = load i32, i32* %i, align 4
  %cmp = icmp slt i32 %idx, {length}
  br i1 %cmp, label %body, label %exit

body:
  %src_ptr = getelementptr inbounds [{length} x i8], [{length} x i8]* @.str.{str_id}.enc, i32 0, i32 %idx
  %enc_byte = load i8, i8* %src_ptr, align 1
  %key_val = load i32, i32* %key, align 4
  %key_byte = trunc i32 %key_val to i8
  %dec_byte = xor i8 %enc_byte, %key_byte
  %dest_ptr = getelementptr inbounds i8, i8* %dest, i32 %idx
  store i8 %dec_byte, i8* %dest_ptr, align 1
  %next_idx = add i32 %idx, 1
  store i32 %next_idx, i32* %i, align 4
  br label %loop

exit:
  ret void
}}
"""
        return stub
    
    def get_stats(self) -> dict:
        """Get encryption statistics"""
        return {
            'strings_encrypted': self.strings_encrypted,
            'key_rotation_enabled': self.key_rotation,
            'unique_keys_used': len(set(self.keys_used))
        }