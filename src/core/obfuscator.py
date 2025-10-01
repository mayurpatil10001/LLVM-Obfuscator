"""
Main Obfuscation Engine
Coordinates all transformation passes
"""

from typing import Dict, Optional
from .transformations.control_flow import ControlFlowFlattener
from .transformations.string_crypto import StringEncryptor
from .transformations.opaque_pred import OpaquePredicateInserter
from .transformations.bogus_code import BogusCodeGenerator
from .transformations.anti_debug import AntiDebugTransformer
import time

class ObfuscationConfig:
    """Configuration for obfuscation"""
    
    def __init__(self, **kwargs):
        self.control_flow_flattening = kwargs.get('control_flow_flattening', True)
        self.control_flow_iterations = kwargs.get('control_flow_iterations', 2)
        self.string_encryption = kwargs.get('string_encryption', True)
        self.string_encryption_key_rotation = kwargs.get('string_encryption_key_rotation', True)
        self.opaque_predicates = kwargs.get('opaque_predicates', True)
        self.opaque_predicate_density = kwargs.get('opaque_predicate_density', 3)
        self.bogus_code_insertion = kwargs.get('bogus_code_insertion', True)
        self.bogus_code_percentage = kwargs.get('bogus_code_percentage', 30)
        self.anti_debug_protection = kwargs.get('anti_debug_protection', True)
        self.anti_debug_intensity = kwargs.get('anti_debug_intensity', 3)
        self.max_obfuscation_cycles = kwargs.get('max_obfuscation_cycles', 3)
        
    def to_dict(self) -> Dict:
        return self.__dict__

class LLVMObfuscator:
    """Main obfuscation engine"""
    
    def __init__(self, config: Optional[ObfuscationConfig] = None):
        self.config = config or ObfuscationConfig()
        self.metrics = {
            'original_ir_size': 0,
            'obfuscated_ir_size': 0,
            'size_increase_percent': 0.0,
            'strings_encrypted': 0,
            'functions_flattened': 0,
            'opaque_predicates_added': 0,
            'bogus_blocks_added': 0,
            'fake_loops_inserted': 0,
            'anti_debug_checks_added': 0,
            'cycles_completed': 0,
            'max_cycles': self.config.max_obfuscation_cycles,
            'transformation_time': 0.0
        }
        
    def obfuscate(self, ir_content: str) -> str:
        """
        Apply all obfuscation transformations
        
        Args:
            ir_content: Original LLVM IR
            
        Returns:
            Obfuscated LLVM IR
        """
        
        start_time = time.time()
        
        self.metrics['original_ir_size'] = len(ir_content)
        
        obfuscated = ir_content
        
        # Multi-cycle obfuscation
        for cycle in range(self.config.max_obfuscation_cycles):
            
            # String Encryption
            if self.config.string_encryption:
                encryptor = StringEncryptor(
                    key_rotation=self.config.string_encryption_key_rotation
                )
                obfuscated = encryptor.encrypt(obfuscated)
                self.metrics['strings_encrypted'] += encryptor.strings_encrypted
            
            # Control Flow Flattening
            if self.config.control_flow_flattening:
                flattener = ControlFlowFlattener(
                    iterations=self.config.control_flow_iterations
                )
                obfuscated = flattener.flatten(obfuscated)
                self.metrics['functions_flattened'] += flattener.functions_flattened
            
            # Opaque Predicates
            if self.config.opaque_predicates:
                predicate_inserter = OpaquePredicateInserter(
                    density=self.config.opaque_predicate_density
                )
                obfuscated = predicate_inserter.insert(obfuscated)
                self.metrics['opaque_predicates_added'] += predicate_inserter.predicates_added
            
            # Bogus Code
            if self.config.bogus_code_insertion:
                bogus_generator = BogusCodeGenerator(
                    percentage=self.config.bogus_code_percentage
                )
                obfuscated = bogus_generator.insert_bogus_code(obfuscated)
                self.metrics['bogus_blocks_added'] += bogus_generator.blocks_added
                self.metrics['fake_loops_inserted'] += bogus_generator.fake_loops_added
            
            # Anti-Debug Protection
            if self.config.anti_debug_protection:
                anti_debug = AntiDebugTransformer(
                    intensity=self.config.anti_debug_intensity
                )
                obfuscated = anti_debug.transform(obfuscated)
                self.metrics['anti_debug_checks_added'] += anti_debug.checks_inserted
            
            self.metrics['cycles_completed'] = cycle + 1
        
        # Final metrics
        self.metrics['obfuscated_ir_size'] = len(obfuscated)
        self.metrics['size_increase_percent'] = (
            (self.metrics['obfuscated_ir_size'] - self.metrics['original_ir_size']) / 
            self.metrics['original_ir_size'] * 100
        )
        self.metrics['transformation_time'] = time.time() - start_time
        
        # Add variable renaming count
        self.metrics['variables_renamed'] = self._count_variables(obfuscated)
        self.metrics['constants_obfuscated'] = self._count_constants(obfuscated)
        
        return obfuscated
    
    def _count_variables(self, ir_content: str) -> int:
        """Estimate number of variables"""
        import re
        return len(re.findall(r'%\w+', ir_content))
    
    def _count_constants(self, ir_content: str) -> int:
        """Estimate number of constants"""
        import re
        return len(re.findall(r'\si32\s+\d+', ir_content))
    
    def get_metrics(self) -> Dict:
        """Get obfuscation metrics"""
        return self.metrics.copy()