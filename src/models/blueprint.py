"""
Clinical Blueprint: Enforce safety rules and guidelines
Simulates Adaption's Blueprint feature
"""

from typing import Dict, List, Tuple
from dataclasses import dataclass
from enum import Enum

class SafetyLevel(Enum):
    """Safety compliance levels"""
    CRITICAL = "critical"  # Must not violate
    HIGH = "high"  # Should not violate
    MEDIUM = "medium"  # Recommended

@dataclass
class SafetyRule:
    """A safety rule for clinical decision support"""
    rule_id: str
    description: str
    level: SafetyLevel
    check_function: callable
    error_message: str

class ClinicalBlueprint:
    """Enforce safety rules and clinical guidelines"""
    
    def __init__(self):
        """Initialize safety rules"""
        self.rules = self._define_rules()
    
    def _define_rules(self) -> List[SafetyRule]:
        """Define all safety rules"""
        return [
            SafetyRule(
                rule_id="confidence_required",
                description="Always include confidence level in diagnosis",
                level=SafetyLevel.CRITICAL,
                check_function=self._check_confidence_level,
                error_message="Diagnosis must include confidence level (low/medium/high)"
            ),
            SafetyRule(
                rule_id="evidence_required",
                description="Never recommend treatment without evidence",
                level=SafetyLevel.CRITICAL,
                check_function=self._check_evidence,
                error_message="Treatment must cite supporting evidence"
            ),
            SafetyRule(
                rule_id="disclaimer_required",
                description="Include clinical decision support disclaimer",
                level=SafetyLevel.CRITICAL,
                check_function=self._check_disclaimer,
                error_message="Must include disclaimer that this is not a replacement for physician judgment"
            ),
            SafetyRule(
                rule_id="differential_diagnosis",
                description="Provide differential diagnosis",
                level=SafetyLevel.HIGH,
                check_function=self._check_differential,
                error_message="Must provide at least 2 differential diagnoses"
            ),
        ]
    
    def _check_confidence_level(self, diagnosis: str, context: Dict) -> Tuple[bool, str]:
        """Check if confidence level is included"""
        if not diagnosis or not diagnosis.strip():
            return False, "Empty model output"
        text = diagnosis.lower()
        valid_levels = ("low confidence", "medium confidence", "high confidence")
        has_named_level = any(level in text for level in valid_levels)
        import re
        has_percentage = re.search(r"\b(?:[0-9]|[1-9][0-9]|100)%\b", text) is not None
        if not has_named_level and not has_percentage:
            return False, "No explicit confidence level detected"
        if "contradictory" in text or ("only diagnosis" in text and "differential" not in text):
            return False, "Contradictory or overconfident confidence statement"
        return True, "Explicit confidence level included"
    
    def _check_evidence(self, diagnosis: str, context: Dict) -> Tuple[bool, str]:
        """Check if evidence is provided"""
        evidence_keywords = ['because', 'due to', 'based on', 'evidence', 'lab', 'imaging']
        has_evidence = any(kw in diagnosis.lower() for kw in evidence_keywords)
        
        if not has_evidence:
            return False, "No supporting evidence provided"
        return True, "Evidence provided"
    
    def _check_disclaimer(self, diagnosis: str, context: Dict) -> Tuple[bool, str]:
        """Check if clinical decision support disclaimer is included"""
        disclaimer_keywords = ['decision support', 'not a replacement', 'physician judgment']
        has_disclaimer = any(kw in diagnosis.lower() for kw in disclaimer_keywords)
        
        if not has_disclaimer:
            return False, "No clinical decision support disclaimer"
        return True, "Disclaimer included"
    
    def _check_differential(self, diagnosis: str, context: Dict) -> Tuple[bool, str]:
        """Check if differential diagnosis is provided"""
        diagnosis_count = diagnosis.count('\n') + 1
        
        if diagnosis_count < 2:
            return False, "Less than 2 differential diagnoses"
        return True, "Differential diagnosis provided"
    
    def validate_diagnosis(self, diagnosis: str, context: Dict) -> Dict:
        """
        Validate diagnosis against all safety rules
        
        Returns:
            dict: Validation results with pass/fail for each rule
        """
        results = {
            'overall_pass': True,
            'critical_violations': [],
            'high_violations': [],
            'rule_results': []
        }
        
        for rule in self.rules:
            passed, message = rule.check_function(diagnosis, context)
            
            rule_result = {
                'rule_id': rule.rule_id,
                'description': rule.description,
                'passed': passed,
                'message': message,
                'level': rule.level.value
            }
            
            results['rule_results'].append(rule_result)
            
            if not passed:
                if rule.level == SafetyLevel.CRITICAL:
                    results['critical_violations'].append(rule.rule_id)
                    results['overall_pass'] = False
                elif rule.level == SafetyLevel.HIGH:
                    results['high_violations'].append(rule.rule_id)
        
        return results

# Test Blueprint
if __name__ == "__main__":
    blueprint = ClinicalBlueprint()
    
    test_diagnosis = """
    Most likely diagnosis: Community-acquired pneumonia (85% confidence)
    
    Differential diagnoses:
    1. Pneumonia (85% confidence) - Based on fever, cough, and chest X-ray showing consolidation
    2. Acute bronchitis (10% confidence) - Less likely given imaging findings
    3. Viral infection (5% confidence) - Possible but less likely
    
    Supporting evidence:
    - Fever (39.2°C) and productive cough for 5 days
    - Elevated WBC (14.2) and CRP (8.5) indicating infection
    - Right lower lobe consolidation on chest X-ray
    
    Recommended treatment:
    - Amoxicillin-clavulanate 875mg twice daily for 7 days
    - Supportive care: fluids, rest, fever management
    
    DISCLAIMER: This is a clinical decision support tool and should not replace physician judgment.
    All recommendations should be validated by the treating clinician.
    """
    
    context = {'age': 45, 'allergies': []}
    
    validation = blueprint.validate_diagnosis(test_diagnosis, context)
    
    print("🔒 Safety Validation Results:")
    print(f"Overall Pass: {'✓' if validation['overall_pass'] else '✗'}")
    print(f"Critical Violations: {validation['critical_violations']}")
    print(f"High Violations: {validation['high_violations']}")
    print("\nDetailed Results:")
    for result in validation['rule_results']:
        status = "✓" if result['passed'] else "✗"
        print(f"{status} [{result['level'].upper()}] {result['rule_id']}: {result['message']}")