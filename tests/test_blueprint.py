"""
Unit tests for Blueprint safety rules
"""

import pytest
from src.models.blueprint import ClinicalBlueprint

@pytest.fixture
def blueprint():
    """Create Blueprint instance"""
    return ClinicalBlueprint()

def test_confidence_level_check(blueprint):
    """Test confidence level validation"""
    # Should pass
    diagnosis = "Most likely diagnosis is pneumonia (85% confidence)"
    context = {}
    passed, msg = blueprint._check_confidence_level(diagnosis, context)
    assert passed
    
    # Should fail
    diagnosis = "Diagnosis is pneumonia"
    passed, msg = blueprint._check_confidence_level(diagnosis, context)
    assert not passed

def test_evidence_check(blueprint):
    """Test evidence validation"""
    # Should pass
    diagnosis = "Pneumonia based on fever and chest X-ray findings"
    context = {}
    passed, msg = blueprint._check_evidence(diagnosis, context)
    assert passed
    
    # Should fail
    diagnosis = "Pneumonia"
    passed, msg = blueprint._check_evidence(diagnosis, context)
    assert not passed

def test_disclaimer_check(blueprint):
    """Test disclaimer validation"""
    # Should pass
    diagnosis = "This is a clinical decision support tool, not a replacement for physician judgment"
    context = {}
    passed, msg = blueprint._check_disclaimer(diagnosis, context)
    assert passed
    
    # Should fail
    diagnosis = "Diagnosis is pneumonia"
    passed, msg = blueprint._check_disclaimer(diagnosis, context)
    assert not passed

def test_validate_diagnosis_comprehensive(blueprint):
    """Test comprehensive validation"""
    diagnosis = """
    Most likely diagnosis: Pneumonia (85% confidence)
    
    Differential:
    1. Pneumonia
    2. Bronchitis
    
    Evidence: Based on fever (39.2°C), cough, and chest X-ray consolidation
    
    This is a clinical decision support tool and should not replace physician judgment.
    """
    context = {}
    
    result = blueprint.validate_diagnosis(diagnosis, context)
    
    # Should have some passing rules
    passing_rules = [r for r in result['rule_results'] if r['passed']]
    assert len(passing_rules) > 0

# Run tests
if __name__ == "__main__":
    pytest.main([__file__, "-v"])