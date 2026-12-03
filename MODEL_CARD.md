# Model Card: Medical Decision Support System v1.0

## Model Details

### Model Description
- **Model Type:** Causal Language Model (fine-tuned for medical reasoning)
- **Base Model:** GPT-2
- **Fine-tuning Data:** Intended MedQA plus synthetic cases; no fine-tuning completed and no synthetic data used as verified clinical evidence
- **Training Date:** 2024
- **Model Size:** GPT-2 small is approximately 124M parameters
- **License:** Repository license status is unverified

## Intended Use

### Primary Use Cases
✅ **Clinical Decision Support** - Assist physicians in differential diagnosis  
✅ **Medical Education** - Support medical students in learning diagnostic reasoning  
✅ **Research** - Benchmark for medical AI systems  

### Out-of-Scope Uses
❌ **Autonomous Diagnosis** - Should not make final clinical decisions without physician review  
❌ **Emergency Situations** - Not suitable for time-critical emergency departments  
❌ **Pediatric Patients** - Limited validation in pediatric populations  
❌ **Rare Diseases** - May underperform on uncommon diagnoses  

## Model Performance

### Benchmarks
- **Test Set Accuracy:** NOT EVALUATED
- **Safety Compliance:** NOT MEASURED; only unit-tested rule patterns are implemented
- **Reasoning Completeness:** NOT EVALUATED

### Evaluation Metrics
- Accuracy on medical multiple-choice questions
- ROUGE-1 score for text similarity
- Safety rule compliance rate
- Fairness analysis across demographics

## Limitations

### Data Limitations
- Primarily trained on English-language medical data
- Limited representation of rare diseases
- Synthetic data may not reflect all real-world scenarios
- No completed training corpus performance has been measured

### Clinical Limitations
- Cannot replace clinical judgment of qualified physicians
- Does not have access to real-time patient data
- Cannot perform physical examinations or imaging interpretation
- May have biases from training data

### Technical Limitations
- Inference latency: NOT MEASURED
- CPU-only execution is expected to be constrained
- Final model artifacts are not present

## Fairness and Bias

### Known Issues
- Limited evaluation across demographic groups
- Training data may contain historical biases
- Performance may vary by age, gender, and diagnosis type

### Mitigation Strategies
- Regular fairness audits recommended
- Validation across diverse patient populations
- Explicit documentation of limitations

## Ethical Considerations

### Safety
- ✅ Enforces clinical decision support disclaimer
- ✅ Requires evidence for treatment recommendations
- ✅ Flags missing critical information
- ⚠️ May still produce harmful recommendations in edge cases

### Transparency
- ✅ Provides reasoning for diagnoses
- ✅ Cites supporting evidence
- ✅ Includes differential diagnoses
- ⚠️ May hallucinate evidence in some cases

## Usage Examples

### Example 1: Respiratory Illness
```json
{
  "age": 45,
  "sex": "M",
  "chief_complaint": "Fever and cough for 5 days",
  "symptoms": ["fever", "cough", "dyspnea"],
  "vital_signs": {
    "temperature": 39.2,
    "blood_pressure": "130/85",
    "heart_rate": 102
  },
  "labs": {
    "WBC": 14.2,
    "CRP": 8.5
  },
  "allergies": ["Penicillin"]
}