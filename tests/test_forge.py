"""
Unit tests for Forge data extraction
"""

import pytest
from src.data.forge import MedicalForge

@pytest.fixture
def forge():
    """Create Forge instance"""
    return MedicalForge()

def test_extract_demographics(forge):
    """Test demographic extraction"""
    text = "45-year-old male patient"
    result = forge.extract_demographics(text)
    
    assert result['age'] == 45
    assert result['sex'] == 'M'

def test_extract_vital_signs(forge):
    """Test vital signs extraction"""
    text = "Temperature 39.2°C, BP 130/85, HR 102"
    result = forge.extract_vital_signs(text)
    
    assert len(result) == 3
    assert result[0].sign_name == 'Temperature'
    assert result[0].value == 39.2

def test_extract_lab_results(forge):
    """Test lab results extraction"""
    text = "WBC 14.2, Hemoglobin 13.5, Creatinine 1.0"
    result = forge.extract_lab_results(text)
    
    assert len(result) == 3
    assert result[0].test_name == 'WBC'
    assert result[0].value == 14.2

def test_extract_symptoms(forge):
    """Test symptom extraction"""
    text = "Patient has fever for 5 days and cough"
    result = forge.extract_symptoms(text)
    
    assert len(result) >= 2
    assert any(s.symptom_name == 'fever' for s in result)

def test_extract_diagnosis(forge):
    """Test diagnosis extraction"""
    text = "Assessment: Community-acquired pneumonia"
    result = forge.extract_diagnosis(text)
    
    assert 'pneumonia' in result.lower()

# Run tests
if __name__ == "__main__":
    pytest.main([__file__, "-v"])