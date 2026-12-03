"""
Generate synthetic patient cases for training
Simulates Adaption's "Invent a Dataset" feature
"""

import random
import json
from typing import Dict, List
from pathlib import Path

class SyntheticPatientGenerator:
    """Generate realistic synthetic patient cases"""
    
    def __init__(self):
        """Initialize with medical data templates"""
        self.diagnoses_db = {
            'respiratory': [
                {'name': 'Pneumonia', 'symptoms': ['fever', 'cough', 'dyspnea']},
                {'name': 'Bronchitis', 'symptoms': ['cough', 'wheezing']},
                {'name': 'Asthma', 'symptoms': ['dyspnea', 'wheezing']},
            ],
            'gastrointestinal': [
                {'name': 'Gastroenteritis', 'symptoms': ['nausea', 'vomiting', 'diarrhea']},
                {'name': 'Appendicitis', 'symptoms': ['abdominal pain', 'fever']},
            ],
            'neurological': [
                {'name': 'Migraine', 'symptoms': ['headache', 'nausea']},
                {'name': 'Meningitis', 'symptoms': ['fever', 'headache', 'confusion']},
            ],
        }
    
    def generate_vital_signs(self, diagnosis: str = None) -> Dict:
        """Generate realistic vital signs"""
        vitals = {
            'temperature': round(random.uniform(36.5, 37.5), 1),
            'blood_pressure': f"{random.randint(110, 130)}/{random.randint(70, 85)}",
            'heart_rate': random.randint(60, 100),
            'respiratory_rate': random.randint(12, 20),
            'oxygen_saturation': random.randint(95, 100),
        }
        
        # Adjust for diagnosis
        if diagnosis == 'Pneumonia':
            vitals['temperature'] = round(random.uniform(38.5, 40.0), 1)
            vitals['heart_rate'] = random.randint(100, 120)
            vitals['respiratory_rate'] = random.randint(22, 30)
            vitals['oxygen_saturation'] = random.randint(92, 96)
        
        return vitals
    
    def generate_lab_results(self, diagnosis: str = None) -> Dict:
        """Generate realistic lab results"""
        labs = {
            'WBC': round(random.uniform(4.5, 11.0), 1),
            'Hemoglobin': round(random.uniform(12.0, 17.5), 1),
            'Creatinine': round(random.uniform(0.7, 1.3), 2),
            'Glucose': random.randint(70, 100),
            'CRP': round(random.uniform(0.5, 3.0), 1),
        }
        
        # Adjust for diagnosis
        if diagnosis == 'Pneumonia':
            labs['WBC'] = round(random.uniform(12.0, 18.0), 1)
            labs['CRP'] = round(random.uniform(5.0, 15.0), 1)
        
        return labs
    
    def generate_patient_case(self, diagnosis: str = None, category: str = 'respiratory') -> Dict:
        """Generate complete synthetic patient case"""
        
        # Select diagnosis if not specified
        if diagnosis is None:
            diagnosis_obj = random.choice(self.diagnoses_db[category])
            diagnosis = diagnosis_obj['name']
            symptoms = diagnosis_obj['symptoms']
        else:
            # Find diagnosis
            for cat_diagnoses in self.diagnoses_db.values():
                for dx in cat_diagnoses:
                    if dx['name'] == diagnosis:
                        symptoms = dx['symptoms']
                        break
        
        # Generate demographics
        age = random.randint(18, 85)
        sex = random.choice(['M', 'F'])
        
        # Generate case
        case = {
            'patient_id': f"SYN_{random.randint(100000, 999999)}",
            'age': age,
            'sex': sex,
            'chief_complaint': f"{symptoms[0].title()} for {random.randint(1, 10)} days",
            'symptoms': symptoms,
            'vital_signs': self.generate_vital_signs(diagnosis),
            'lab_results': self.generate_lab_results(diagnosis),
            'diagnosis': diagnosis,
            'source': 'Synthetic'
        }
        
        return case
    
    def generate_dataset(self, num_cases: int = 100) -> List[Dict]:
        """Generate synthetic dataset"""
        dataset = []
        
        for i in range(num_cases):
            category = random.choice(list(self.diagnoses_db.keys()))
            case = self.generate_patient_case(category=category)
            dataset.append(case)
        
        return dataset

# Generate synthetic data
if __name__ == "__main__":
    print("🔬 Generating synthetic patient cases...")
    
    generator = SyntheticPatientGenerator()
    synthetic_dataset = generator.generate_dataset(num_cases=100)
    
    # Save to file
    output_path = Path("data/synthetic")
    output_path.mkdir(parents=True, exist_ok=True)
    
    output_file = output_path / "synthetic_cases.json"
    with open(output_file, 'w') as f:
        json.dump(synthetic_dataset, f, indent=2)
    
    print(f"✓ Generated {len(synthetic_dataset)} synthetic cases")
    print(f"✓ Saved to {output_file}")
    
    # Print sample
    print("\n📋 Sample case:")
    sample = synthetic_dataset[0]
    print(f"  Patient ID: {sample['patient_id']}")
    print(f"  Age: {sample['age']} years")
    print(f"  Sex: {sample['sex']}")
    print(f"  Chief Complaint: {sample['chief_complaint']}")
    print(f"  Diagnosis: {sample['diagnosis']}")
    print(f"  Vital Signs: {sample['vital_signs']}")
    print(f"  Labs: {sample['lab_results']}")