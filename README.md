# Rule-Based Expert System

## Project Overview
A Rule-Based Expert System built in Python that diagnoses 
diseases based on user-entered symptoms. It uses Forward 
Chaining to infer conclusions step by step, just like a 
medical expert would reason.

---

## Project Structure
```
Expert_System/
├── models.py          → Rule and KnowledgeBase classes
├── rules.py           → All disease rules (100+ rules)
├── expert_system.py   → ForwardChainer engine and main game
└── README.md          → Project documentation
```

---

## How It Works
1. User enters symptoms separated by commas
2. System matches symptoms against if-then rules
3. Forward chaining fires matching rules one by one
4. Each fired rule adds a new fact (disease) to knowledge base
5. Process repeats until no new facts can be inferred
6. Only detected diseases are shown (not the symptoms)
7. Recommendation given based on severity

---

## Algorithm Used
- **Forward Chaining** — starts from known facts (symptoms)
  and applies rules to infer new facts (diseases)
- Runs in a loop until fixed point is reached
- Fixed point = no new facts can be added

---

## Disease Categories Covered
| Category | Diseases |
|---|---|
| Period Pain | Dysmenorrhea, Menorrhagia, PMS |
| PCOD | Hormonal Imbalance, Metabolic Syndrome |
| PCOS | Hyperandrogenism, Anovulation |
| COVID-19 | Mild, Moderate, Severe, ICU |
| Infant Diseases | Jaundice, Meningitis, Gastroenteritis |
| Rural Diseases | Malaria, Typhoid, Tuberculosis, Dengue, Cholera |
| Elderly Diseases | Diabetes, Stroke, Parkinson's, Alzheimer's |

---

## Features
- 100+ if-then rules across 7 disease categories
- Forward chaining with multi-step inference
- Inference log showing complete reasoning path
- Only detected diseases shown in output
- Recommendation based on severity (urgent/specialist/general)
- Loop — test multiple symptoms without restarting
- Separate rules file for easy expansion
- Clean modular code across 3 files

```
python expert_system.py
```

---

## Example Usage
```
=== Expert System ===
Enter symptoms (comma-separated) or 'quit' to exit:
> fever, chills, sweating, headache

--- Inference Log ---
  Initial facts: {'fever', 'chills', 'sweating', 'headache'}
  Step: IF fever AND chills → added 'malaria_suspected'
  Step: IF malaria_suspected AND headache → added 'malaria_confirmed'
  Final facts: {'fever', 'chills', 'sweating', 'headache',
               'malaria_suspected', 'malaria_confirmed'}

--- Diseases Detected ---
  1. Malaria Confirmed
  2. Malaria Suspected

--- Recommendation ---
  Please consult a general physician.
```

---

## Symptom Examples to Test
| Type These Symptoms | Disease Detected |
|---|---|
| fever, chills, sweating, headache | Malaria |
| cough, night_sweats, weight_loss | Tuberculosis |
| irregular_periods, weight_gain, acne | PCOD |
| forgetfulness, confusion, personality_change | Alzheimer's |
| sudden_weakness, slurred_speech, facial_drooping | Stroke |
| fever, dry_cough, loss_of_smell | COVID-19 |
| cramps, bloating, back_pain | Period Pain |
| high_fever, rash, poor_feeding | Infant Disease |

---

## Requirements
- Python 3.7+
- No external libraries needed (built-in Python only)

---

## File Details
| File | Purpose |
|---|---|
| models.py | Contains Rule and KnowledgeBase classes |
| rules.py | All 100+ disease rules in load_rules() function |
| expert_system.py | ForwardChainer engine + main() function |

---

## Author
- Name: Palak Jane
- Program: SyntecxHub AI/ML Internship
- Project: Project 2 — Rule-Based Expert System
- Week: Week 1
```

---

