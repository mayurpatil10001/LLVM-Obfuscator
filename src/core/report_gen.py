"""
Report Generator - Creates detailed obfuscation reports
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List
import hashlib

class ReportGenerator:
    """Generates comprehensive obfuscation reports"""
    
    def __init__(self):
        self.report_data = {}
        
    def generate_report(
        self,
        input_file: str,
        output_file: str,
        config: Dict,
        metrics: Dict,
        compilation_stats: Dict
    ) -> str:
        """
        Generate comprehensive obfuscation report
        
        Args:
            input_file: Original source file
            output_file: Obfuscated output file
            config: Obfuscation configuration
            metrics: Obfuscation metrics
            compilation_stats: Compilation statistics
            
        Returns:
            Report content as string
        """
        
        self.report_data = {
            'metadata': self._generate_metadata(input_file, output_file),
            'input_parameters': config,
            'output_attributes': self._generate_output_attributes(output_file, metrics),
            'obfuscation_details': self._generate_obfuscation_details(metrics),
            'compilation_info': compilation_stats,
            'security_analysis': self._generate_security_analysis(metrics)
        }
        
        # Generate HTML report
        html_report = self._generate_html_report()
        
        # Save report
        report_path = self._save_report(html_report, output_file)
        
        return html_report, report_path
    
    def _generate_metadata(self, input_file: str, output_file: str) -> Dict:
        """Generate report metadata"""
        return {
            'report_generated': datetime.now().isoformat(),
            'input_file': input_file,
            'output_file': output_file,
            'tool_version': '1.0.0',
            'llvm_version': 'LLVM 15.0+',
            'operator': 'NTRO Operator'
        }
    
    def _generate_output_attributes(self, output_file: str, metrics: Dict) -> Dict:
        """Generate output file attributes"""
        
        file_size = 0
        file_hash = 'N/A'
        
        if Path(output_file).exists():
            file_size = Path(output_file).stat().st_size
            with open(output_file, 'rb') as f:
                file_hash = hashlib.sha256(f.read()).hexdigest()
        
        return {
            'file_size': file_size,
            'file_size_human': self._human_readable_size(file_size),
            'sha256_hash': file_hash,
            'size_increase_percent': metrics.get('size_increase_percent', 0),
            'obfuscation_methods': self._list_obfuscation_methods(metrics)
        }
    
    def _generate_obfuscation_details(self, metrics: Dict) -> Dict:
        """Generate detailed obfuscation statistics"""
        return {
            'bogus_code': {
                'blocks_added': metrics.get('bogus_blocks_added', 0),
                'fake_loops_inserted': metrics.get('fake_loops_inserted', 0),
                'estimated_percentage': self._calculate_bogus_percentage(metrics)
            },
            'cycles': {
                'completed': metrics.get('cycles_completed', 0),
                'requested': metrics.get('max_cycles', 0)
            },
            'string_obfuscation': {
                'strings_encrypted': metrics.get('strings_encrypted', 0),
                'encryption_method': 'XOR with key rotation'
            },
            'control_flow': {
                'functions_flattened': metrics.get('functions_flattened', 0),
                'opaque_predicates_added': metrics.get('opaque_predicates_added', 0)
            },
            'code_transformations': {
                'variables_renamed': metrics.get('variables_renamed', 0),
                'constants_obfuscated': metrics.get('constants_obfuscated', 0)
            }
        }
    
    def _generate_security_analysis(self, metrics: Dict) -> Dict:
        """Generate security analysis"""
        
        # Calculate obfuscation score (0-100)
        score = 0
        
        if metrics.get('strings_encrypted', 0) > 0:
            score += 15
        if metrics.get('functions_flattened', 0) > 0:
            score += 25
        if metrics.get('opaque_predicates_added', 0) > 0:
            score += 20
        if metrics.get('bogus_blocks_added', 0) > 0:
            score += 15
        if metrics.get('variables_renamed', 0) > 0:
            score += 10
        if metrics.get('cycles_completed', 0) >= 2:
            score += 15
        
        difficulty = 'Low'
        if score >= 80:
            difficulty = 'Very High'
        elif score >= 60:
            difficulty = 'High'
        elif score >= 40:
            difficulty = 'Medium'
        
        return {
            'obfuscation_score': min(score, 100),
            'reverse_engineering_difficulty': difficulty,
            'estimated_analysis_time': self._estimate_analysis_time(score),
            'protection_features': self._list_protection_features(metrics)
        }
    
    def _list_obfuscation_methods(self, metrics: Dict) -> List[str]:
        """List all applied obfuscation methods"""
        methods = []
        
        if metrics.get('strings_encrypted', 0) > 0:
            methods.append('String Encryption')
        if metrics.get('functions_flattened', 0) > 0:
            methods.append('Control Flow Flattening')
        if metrics.get('opaque_predicates_added', 0) > 0:
            methods.append('Opaque Predicates')
        if metrics.get('bogus_blocks_added', 0) > 0:
            methods.append('Dead Code Insertion')
        if metrics.get('variables_renamed', 0) > 0:
            methods.append('Symbol Obfuscation')
        
        return methods
    
    def _list_protection_features(self, metrics: Dict) -> List[str]:
        """List active protection features"""
        features = []
        
        features.append('LLVM IR-level obfuscation')
        
        if metrics.get('strings_encrypted', 0) > 0:
            features.append('Encrypted string literals')
        if metrics.get('functions_flattened', 0) > 0:
            features.append('Flattened control flow graphs')
        if metrics.get('opaque_predicates_added', 0) > 0:
            features.append('Opaque predicate injection')
        if metrics.get('bogus_blocks_added', 0) > 0:
            features.append('Unreachable code blocks')
        
        return features
    
    def _calculate_bogus_percentage(self, metrics: Dict) -> float:
        """Calculate percentage of bogus code"""
        original = metrics.get('original_ir_size', 1)
        obfuscated = metrics.get('obfuscated_ir_size', 1)
        
        if original == 0:
            return 0
        
        increase = ((obfuscated - original) / original) * 100
        return round(increase, 2)
    
    def _estimate_analysis_time(self, score: int) -> str:
        """Estimate time required for reverse engineering"""
        if score >= 80:
            return 'Several weeks to months'
        elif score >= 60:
            return '1-2 weeks'
        elif score >= 40:
            return 'Several days'
        else:
            return '1-2 days'
    
    def _human_readable_size(self, size: int) -> str:
        """Convert bytes to human readable format"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"{size:.2f} {unit}"
            size /= 1024.0
        return f"{size:.2f} TB"
    
    def _generate_html_report(self) -> str:
        """Generate HTML formatted report"""
        
        html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>LLVM Obfuscation Report</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 20px;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        .header h1 {{
            margin: 0;
            font-size: 32px;
        }}
        .header p {{
            margin: 10px 0 0 0;
            opacity: 0.9;
        }}
        .content {{
            padding: 30px;
        }}
        .section {{
            margin-bottom: 30px;
            border-left: 4px solid #667eea;
            padding-left: 20px;
        }}
        .section h2 {{
            color: #667eea;
            margin-top: 0;
            font-size: 24px;
        }}
        .metrics-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }}
        .metric-card {{
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        .metric-card h3 {{
            margin: 0 0 10px 0;
            color: #333;
            font-size: 16px;
        }}
        .metric-value {{
            font-size: 32px;
            font-weight: bold;
            color: #667eea;
        }}
        .metric-unit {{
            font-size: 14px;
            color: #666;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}
        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        th {{
            background-color: #667eea;
            color: white;
            font-weight: 600;
        }}
        tr:hover {{
            background-color: #f5f5f5;
        }}
        .badge {{
            display: inline-block;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: bold;
            margin: 3px;
        }}
        .badge-success {{
            background-color: #4caf50;
            color: white;
        }}
        .badge-warning {{
            background-color: #ff9800;
            color: white;
        }}
        .badge-info {{
            background-color: #2196f3;
            color: white;
        }}
        .score-bar {{
            width: 100%;
            height: 30px;
            background-color: #e0e0e0;
            border-radius: 15px;
            overflow: hidden;
            margin: 10px 0;
        }}
        .score-fill {{
            height: 100%;
            background: linear-gradient(90deg, #4caf50 0%, #8bc34a 50%, #ffeb3b 75%, #ff9800 100%);
            transition: width 0.5s ease;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: bold;
        }}
        .footer {{
            background-color: #f5f5f5;
            padding: 20px;
            text-align: center;
            color: #666;
            font-size: 14px;
        }}
        ul {{
            list-style: none;
            padding: 0;
        }}
        ul li::before {{
            content: "✓ ";
            color: #4caf50;
            font-weight: bold;
            margin-right: 8px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔒 LLVM Code Obfuscation Report</h1>
            <p>Generated by NTRO Obfuscation Tool v1.0</p>
            <p>{self.report_data['metadata']['report_generated']}</p>
        </div>
        
        <div class="content">
            <!-- Metadata Section -->
            <div class="section">
                <h2>📋 Report Metadata</h2>
                <table>
                    <tr>
                        <th>Property</th>
                        <th>Value</th>
                    </tr>
                    <tr>
                        <td>Input File</td>
                        <td>{self.report_data['metadata']['input_file']}</td>
                    </tr>
                    <tr>
                        <td>Output File</td>
                        <td>{self.report_data['metadata']['output_file']}</td>
                    </tr>
                    <tr>
                        <td>Tool Version</td>
                        <td>{self.report_data['metadata']['tool_version']}</td>
                    </tr>
                    <tr>
                        <td>LLVM Version</td>
                        <td>{self.report_data['metadata']['llvm_version']}</td>
                    </tr>
                </table>
            </div>
            
            <!-- Input Parameters Section -->
            <div class="section">
                <h2>⚙️ Input Parameters</h2>
                <div class="metrics-grid">
                    {self._generate_config_badges()}
                </div>
                <table>
                    <tr>
                        <th>Parameter</th>
                        <th>Value</th>
                    </tr>
                    {self._generate_config_rows()}
                </table>
            </div>
            
            <!-- Output Attributes Section -->
            <div class="section">
                <h2>📦 Output File Attributes</h2>
                <div class="metrics-grid">
                    <div class="metric-card">
                        <h3>File Size</h3>
                        <div class="metric-value">{self.report_data['output_attributes']['file_size_human']}</div>
                    </div>
                    <div class="metric-card">
                        <h3>Size Increase</h3>
                        <div class="metric-value">{self.report_data['output_attributes']['size_increase_percent']:.1f}<span class="metric-unit">%</span></div>
                    </div>
                    <div class="metric-card">
                        <h3>Obfuscation Methods</h3>
                        <div class="metric-value">{len(self.report_data['output_attributes']['obfuscation_methods'])}</div>
                    </div>
                </div>
                <p><strong>SHA-256:</strong> <code>{self.report_data['output_attributes']['sha256_hash']}</code></p>
                <p><strong>Methods Applied:</strong></p>
                <div>
                    {self._generate_method_badges()}
                </div>
            </div>
            
            <!-- Obfuscation Details Section -->
            <div class="section">
                <h2>🔐 Obfuscation Details</h2>
                
                <h3>Bogus Code Information</h3>
                <div class="metrics-grid">
                    <div class="metric-card">
                        <h3>Bogus Blocks Added</h3>
                        <div class="metric-value">{self.report_data['obfuscation_details']['bogus_code']['blocks_added']}</div>
                    </div>
                    <div class="metric-card">
                        <h3>Fake Loops Inserted</h3>
                        <div class="metric-value">{self.report_data['obfuscation_details']['bogus_code']['fake_loops_inserted']}</div>
                    </div>
                    <div class="metric-card">
                        <h3>Bogus Code %</h3>
                        <div class="metric-value">{self.report_data['obfuscation_details']['bogus_code']['estimated_percentage']:.1f}<span class="metric-unit">%</span></div>
                    </div>
                </div>
                
                <h3>Obfuscation Cycles</h3>
                <div class="metrics-grid">
                    <div class="metric-card">
                        <h3>Cycles Completed</h3>
                        <div class="metric-value">{self.report_data['obfuscation_details']['cycles']['completed']}</div>
                    </div>
                    <div class="metric-card">
                        <h3>Cycles Requested</h3>
                        <div class="metric-value">{self.report_data['obfuscation_details']['cycles']['requested']}</div>
                    </div>
                </div>
                
                <h3>String Obfuscation/Encryption</h3>
                <div class="metrics-grid">
                    <div class="metric-card">
                        <h3>Strings Encrypted</h3>
                        <div class="metric-value">{self.report_data['obfuscation_details']['string_obfuscation']['strings_encrypted']}</div>
                    </div>
                    <div class="metric-card">
                        <h3>Encryption Method</h3>
                        <div style="margin-top: 10px; font-size: 16px; color: #333;">
                            {self.report_data['obfuscation_details']['string_obfuscation']['encryption_method']}
                        </div>
                    </div>
                </div>
                
                <h3>Control Flow Transformations</h3>
                <div class="metrics-grid">
                    <div class="metric-card">
                        <h3>Functions Flattened</h3>
                        <div class="metric-value">{self.report_data['obfuscation_details']['control_flow']['functions_flattened']}</div>
                    </div>
                    <div class="metric-card">
                        <h3>Opaque Predicates</h3>
                        <div class="metric-value">{self.report_data['obfuscation_details']['control_flow']['opaque_predicates_added']}</div>
                    </div>
                </div>
                
                <h3>Code Transformations</h3>
                <div class="metrics-grid">
                    <div class="metric-card">
                        <h3>Variables Renamed</h3>
                        <div class="metric-value">{self.report_data['obfuscation_details']['code_transformations']['variables_renamed']}</div>
                    </div>
                    <div class="metric-card">
                        <h3>Constants Obfuscated</h3>
                        <div class="metric-value">{self.report_data['obfuscation_details']['code_transformations']['constants_obfuscated']}</div>
                    </div>
                </div>
            </div>
            
            <!-- Security Analysis Section -->
            <div class="section">
                <h2>🛡️ Security Analysis</h2>
                
                <h3>Obfuscation Strength Score</h3>
                <div class="score-bar">
                    <div class="score-fill" style="width: {self.report_data['security_analysis']['obfuscation_score']}%;">
                        {self.report_data['security_analysis']['obfuscation_score']}/100
                    </div>
                </div>
                
                <div class="metrics-grid">
                    <div class="metric-card">
                        <h3>RE Difficulty</h3>
                        <div style="margin-top: 10px;">
                            <span class="badge badge-success">{self.report_data['security_analysis']['reverse_engineering_difficulty']}</span>
                        </div>
                    </div>
                    <div class="metric-card">
                        <h3>Est. Analysis Time</h3>
                        <div style="margin-top: 10px; font-size: 16px; color: #333;">
                            {self.report_data['security_analysis']['estimated_analysis_time']}
                        </div>
                    </div>
                </div>
                
                <h3>Protection Features Active</h3>
                <ul>
                    {self._generate_feature_list()}
                </ul>
            </div>
        </div>
        
        <div class="footer">
            <p>© 2025 National Technical Research Organisation (NTRO)</p>
            <p>This report contains sensitive information - Handle with appropriate security clearance</p>
        </div>
    </div>
</body>
</html>
"""
        return html
    
    def _generate_config_badges(self) -> str:
        """Generate configuration badges"""
        enabled_features = []
        config = self.report_data['input_parameters']
        
        if config.get('control_flow_flattening'):
            enabled_features.append('Control Flow')
        if config.get('string_encryption'):
            enabled_features.append('String Encryption')
        if config.get('opaque_predicates'):
            enabled_features.append('Opaque Predicates')
        if config.get('bogus_code_insertion'):
            enabled_features.append('Bogus Code')
        
        badges = '<div style="margin: 10px 0;">'
        for feature in enabled_features:
            badges += f'<span class="badge badge-success">{feature}</span>'
        badges += '</div>'
        
        return badges
    
    def _generate_config_rows(self) -> str:
        """Generate configuration table rows"""
        rows = ""
        config = self.report_data['input_parameters']
        
        for key, value in config.items():
            display_key = key.replace('_', ' ').title()
            display_value = str(value)
            if isinstance(value, bool):
                display_value = '✓ Enabled' if value else '✗ Disabled'
            rows += f"<tr><td>{display_key}</td><td>{display_value}</td></tr>"
        
        return rows
    
    def _generate_method_badges(self) -> str:
        """Generate method badges"""
        methods = self.report_data['output_attributes']['obfuscation_methods']
        badges = ""
        for method in methods:
            badges += f'<span class="badge badge-info">{method}</span>'
        return badges
    
    def _generate_feature_list(self) -> str:
        """Generate protection features list"""
        features = self.report_data['security_analysis']['protection_features']
        items = ""
        for feature in features:
            items += f"<li>{feature}</li>"
        return items
    
    def _save_report(self, html_content: str, output_file: str) -> str:
        """Save report to file"""
        output_path = Path(output_file).parent
        report_name = Path(output_file).stem + '_report.html'
        report_path = output_path / report_name
        
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return str(report_path)
    
    def export_json(self, output_path: str):
        """Export report data as JSON"""
        with open(output_path, 'w') as f:
            json.dump(self.report_data, f, indent=2)
    
    def export_text(self, output_path: str):
        """Export report as plain text"""
        text = f"""
LLVM CODE OBFUSCATION REPORT
{'='*60}

Generated: {self.report_data['metadata']['report_generated']}
Tool Version: {self.report_data['metadata']['tool_version']}

INPUT FILE: {self.report_data['metadata']['input_file']}
OUTPUT FILE: {self.report_data['metadata']['output_file']}

OUTPUT ATTRIBUTES
{'-'*60}
File Size: {self.report_data['output_attributes']['file_size_human']}
Size Increase: {self.report_data['output_attributes']['size_increase_percent']:.1f}%
SHA-256: {self.report_data['output_attributes']['sha256_hash']}

OBFUSCATION DETAILS
{'-'*60}
Bogus Blocks Added: {self.report_data['obfuscation_details']['bogus_code']['blocks_added']}
Fake Loops Inserted: {self.report_data['obfuscation_details']['bogus_code']['fake_loops_inserted']}
Cycles Completed: {self.report_data['obfuscation_details']['cycles']['completed']}
Strings Encrypted: {self.report_data['obfuscation_details']['string_obfuscation']['strings_encrypted']}
Functions Flattened: {self.report_data['obfuscation_details']['control_flow']['functions_flattened']}
Opaque Predicates Added: {self.report_data['obfuscation_details']['control_flow']['opaque_predicates_added']}

SECURITY ANALYSIS
{'-'*60}
Obfuscation Score: {self.report_data['security_analysis']['obfuscation_score']}/100
RE Difficulty: {self.report_data['security_analysis']['reverse_engineering_difficulty']}
Est. Analysis Time: {self.report_data['security_analysis']['estimated_analysis_time']}

{'='*60}
© 2025 NTRO - Classified Information
"""
        
        with open(output_path, 'w') as f:
            f.write(text)