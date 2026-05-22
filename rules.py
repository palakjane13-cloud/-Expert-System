from models import Rule, KnowledgeBase

def load_rules():
    kb = KnowledgeBase()

    # --- Common General Rules (single symptom inferences) ---
    kb.add_rule(Rule(["fever"], "infection"))
    kb.add_rule(Rule(["cough"], "respiratory_issue"))
    kb.add_rule(Rule(["fatigue"], "weakness"))
    kb.add_rule(Rule(["headache"], "stress_or_fever"))
    kb.add_rule(Rule(["rash"], "skin_condition"))
    kb.add_rule(Rule(["vomiting"], "gastric_issue"))
    kb.add_rule(Rule(["diarrhea"], "gastric_issue"))
    kb.add_rule(Rule(["weight_loss"], "metabolic_concern"))
    kb.add_rule(Rule(["sweating"], "fever_or_infection"))
    kb.add_rule(Rule(["chills"], "fever_or_infection"))
    kb.add_rule(Rule(["body_ache"], "viral_infection"))
    kb.add_rule(Rule(["breathlessness"], "respiratory_concern"))
    kb.add_rule(Rule(["joint_pain"], "inflammatory_condition"))
    kb.add_rule(Rule(["chest_pain"], "cardiac_concern"))
    kb.add_rule(Rule(["nausea"], "gastric_issue"))
    kb.add_rule(Rule(["bloating"], "digestive_issue"))
    kb.add_rule(Rule(["back_pain"], "musculoskeletal_issue"))
    kb.add_rule(Rule(["cramps"], "muscular_issue"))
    kb.add_rule(Rule(["swelling"], "inflammatory_condition"))
    kb.add_rule(Rule(["itching"], "skin_condition"))

    # --- COVID-19 ---
    kb.add_rule(Rule(["fever", "cough"], "covid_suspected"))
    kb.add_rule(Rule(["fever", "breathlessness"], "covid_suspected"))
    kb.add_rule(Rule(["loss_of_smell"], "covid_suspected"))
    kb.add_rule(Rule(["loss_of_taste"], "covid_suspected"))
    kb.add_rule(Rule(["covid_suspected", "breathlessness"], "covid_moderate"))
    kb.add_rule(Rule(["covid_suspected", "chest_pain"], "covid_severe"))
    kb.add_rule(Rule(["covid_moderate", "chest_pain"], "covid_severe"))

    # --- Malaria ---
    kb.add_rule(Rule(["fever", "chills"], "malaria_suspected"))
    kb.add_rule(Rule(["fever", "sweating"], "malaria_suspected"))
    kb.add_rule(Rule(["malaria_suspected", "headache"], "malaria_confirmed"))
    kb.add_rule(Rule(["malaria_suspected", "body_ache"], "malaria_confirmed"))
    kb.add_rule(Rule(["malaria_suspected", "fatigue"], "malaria_confirmed"))

    # --- Dengue ---
    kb.add_rule(Rule(["fever", "rash"], "dengue_suspected"))
    kb.add_rule(Rule(["fever", "joint_pain"], "dengue_suspected"))
    kb.add_rule(Rule(["dengue_suspected", "fatigue"], "dengue_confirmed"))
    kb.add_rule(Rule(["dengue_suspected", "headache"], "dengue_confirmed"))
    kb.add_rule(Rule(["dengue_suspected", "body_ache"], "dengue_confirmed"))

    # --- Typhoid ---
    kb.add_rule(Rule(["fever", "stomach_pain"], "typhoid_suspected"))
    kb.add_rule(Rule(["fever", "nausea"], "typhoid_suspected"))
    kb.add_rule(Rule(["typhoid_suspected", "headache"], "typhoid_confirmed"))
    kb.add_rule(Rule(["typhoid_suspected", "fatigue"], "typhoid_confirmed"))
    kb.add_rule(Rule(["typhoid_suspected", "body_ache"], "typhoid_confirmed"))

    # --- Tuberculosis ---
    kb.add_rule(Rule(["cough", "weight_loss"], "tuberculosis_suspected"))
    kb.add_rule(Rule(["cough", "night_sweats"], "tuberculosis_suspected"))
    kb.add_rule(Rule(["cough", "fatigue"], "tuberculosis_suspected"))
    kb.add_rule(Rule(["tuberculosis_suspected", "chest_pain"], "tuberculosis_confirmed"))
    kb.add_rule(Rule(["tuberculosis_suspected", "breathlessness"], "tuberculosis_confirmed"))
    kb.add_rule(Rule(["tuberculosis_suspected", "fever"], "tuberculosis_confirmed"))

    # --- Cholera ---
    kb.add_rule(Rule(["diarrhea", "vomiting"], "cholera_suspected"))
    kb.add_rule(Rule(["cholera_suspected", "fatigue"], "cholera_confirmed"))
    kb.add_rule(Rule(["cholera_suspected", "weakness"], "cholera_confirmed"))

    # --- Hepatitis ---
    kb.add_rule(Rule(["jaundice", "fatigue"], "hepatitis_suspected"))
    kb.add_rule(Rule(["jaundice", "nausea"], "hepatitis_suspected"))
    kb.add_rule(Rule(["hepatitis_suspected", "fever"], "hepatitis_confirmed"))
    kb.add_rule(Rule(["hepatitis_suspected", "stomach_pain"], "hepatitis_confirmed"))

    # --- Chikungunya ---
    kb.add_rule(Rule(["fever", "joint_pain"], "chikungunya_suspected"))
    kb.add_rule(Rule(["chikungunya_suspected", "rash"], "chikungunya_confirmed"))
    kb.add_rule(Rule(["chikungunya_suspected", "swelling"], "chikungunya_confirmed"))

    # --- Period Pain ---
    kb.add_rule(Rule(["cramps", "bloating"], "dysmenorrhea"))
    kb.add_rule(Rule(["cramps", "back_pain"], "dysmenorrhea"))
    kb.add_rule(Rule(["cramps", "nausea"], "dysmenorrhea"))
    kb.add_rule(Rule(["heavy_bleeding", "cramps"], "menorrhagia"))
    kb.add_rule(Rule(["heavy_bleeding", "fatigue"], "menorrhagia"))
    kb.add_rule(Rule(["mood_swings", "bloating"], "pms"))
    kb.add_rule(Rule(["mood_swings", "fatigue"], "pms"))
    kb.add_rule(Rule(["dysmenorrhea", "heavy_bleeding"], "consult_gynecologist"))
    kb.add_rule(Rule(["menorrhagia", "fatigue"], "consult_gynecologist"))

    # --- PCOD ---
    kb.add_rule(Rule(["irregular_periods", "weight_gain"], "pcod_suspected"))
    kb.add_rule(Rule(["irregular_periods", "acne"], "pcod_suspected"))
    kb.add_rule(Rule(["irregular_periods", "fatigue"], "pcod_suspected"))
    kb.add_rule(Rule(["acne", "facial_hair"], "pcod_suspected"))
    kb.add_rule(Rule(["pcod_suspected", "hair_loss"], "pcod_confirmed"))
    kb.add_rule(Rule(["pcod_suspected", "weight_gain"], "pcod_confirmed"))
    kb.add_rule(Rule(["pcod_suspected", "mood_swings"], "pcod_confirmed"))
    kb.add_rule(Rule(["pcod_confirmed", "fatigue"], "consult_gynecologist"))

    # --- PCOS ---
    kb.add_rule(Rule(["missed_periods", "weight_gain"], "pcos_suspected"))
    kb.add_rule(Rule(["missed_periods", "acne"], "pcos_suspected"))
    kb.add_rule(Rule(["missed_periods", "excess_hair"], "pcos_suspected"))
    kb.add_rule(Rule(["pcos_suspected", "bloating"], "pcos_confirmed"))
    kb.add_rule(Rule(["pcos_suspected", "fatigue"], "pcos_confirmed"))
    kb.add_rule(Rule(["pcos_suspected", "mood_swings"], "pcos_confirmed"))
    kb.add_rule(Rule(["pcos_confirmed", "weight_gain"], "consult_gynecologist"))

    # --- Diabetes ---
    kb.add_rule(Rule(["frequent_urination", "fatigue"], "diabetes_suspected"))
    kb.add_rule(Rule(["frequent_urination", "weight_loss"], "diabetes_suspected"))
    kb.add_rule(Rule(["excessive_thirst", "fatigue"], "diabetes_suspected"))
    kb.add_rule(Rule(["diabetes_suspected", "blurred_vision"], "diabetes_confirmed"))
    kb.add_rule(Rule(["diabetes_suspected", "weight_loss"], "diabetes_confirmed"))
    kb.add_rule(Rule(["diabetes_suspected", "headache"], "diabetes_confirmed"))

    # --- Heart Issues ---
    kb.add_rule(Rule(["chest_pain", "breathlessness"], "heart_issue_suspected"))
    kb.add_rule(Rule(["chest_pain", "sweating"], "heart_issue_suspected"))
    kb.add_rule(Rule(["heart_issue_suspected", "left_arm_pain"], "heart_attack_emergency"))
    kb.add_rule(Rule(["heart_issue_suspected", "fatigue"], "heart_failure_suspected"))
    kb.add_rule(Rule(["heart_failure_suspected", "swelling"], "congestive_heart_failure"))

    # --- Stroke ---
    kb.add_rule(Rule(["sudden_weakness", "headache"], "stroke_suspected"))
    kb.add_rule(Rule(["sudden_weakness", "confusion"], "stroke_suspected"))
    kb.add_rule(Rule(["stroke_suspected", "slurred_speech"], "stroke_emergency"))
    kb.add_rule(Rule(["stroke_suspected", "facial_drooping"], "stroke_emergency"))

    # --- Hypertension ---
    kb.add_rule(Rule(["headache", "blurred_vision"], "hypertension_suspected"))
    kb.add_rule(Rule(["high_bp", "headache"], "hypertension_suspected"))
    kb.add_rule(Rule(["hypertension_suspected", "chest_pain"], "hypertensive_crisis"))
    kb.add_rule(Rule(["hypertension_suspected", "breathlessness"], "hypertensive_crisis"))

    # --- Arthritis ---
    kb.add_rule(Rule(["joint_pain", "swelling"], "arthritis_suspected"))
    kb.add_rule(Rule(["joint_pain", "stiffness"], "arthritis_suspected"))
    kb.add_rule(Rule(["arthritis_suspected", "fatigue"], "rheumatoid_arthritis"))
    kb.add_rule(Rule(["arthritis_suspected", "morning_stiffness"], "rheumatoid_arthritis"))

    # --- Parkinson's ---
    kb.add_rule(Rule(["tremors", "stiffness"], "parkinsons_suspected"))
    kb.add_rule(Rule(["tremors", "slow_movement"], "parkinsons_suspected"))
    kb.add_rule(Rule(["parkinsons_suspected", "balance_issues"], "parkinsons_confirmed"))
    kb.add_rule(Rule(["parkinsons_suspected", "fatigue"], "parkinsons_confirmed"))

    # --- Alzheimer's ---
    kb.add_rule(Rule(["forgetfulness", "confusion"], "dementia_suspected"))
    kb.add_rule(Rule(["forgetfulness", "mood_swings"], "dementia_suspected"))
    kb.add_rule(Rule(["dementia_suspected", "personality_change"], "alzheimers_suspected"))
    kb.add_rule(Rule(["dementia_suspected", "fatigue"], "alzheimers_suspected"))

    # --- Infant Diseases ---
    kb.add_rule(Rule(["high_fever", "rash"], "roseola_suspected"))
    kb.add_rule(Rule(["high_fever", "crying"], "roseola_suspected"))
    kb.add_rule(Rule(["yellow_skin", "fatigue"], "neonatal_jaundice"))
    kb.add_rule(Rule(["yellow_skin", "poor_feeding"], "neonatal_jaundice"))
    kb.add_rule(Rule(["crying", "ear_pulling"], "ear_infection"))
    kb.add_rule(Rule(["vomiting", "diarrhea"], "gastroenteritis"))
    kb.add_rule(Rule(["high_fever", "stiff_neck"], "meningitis_suspected"))
    kb.add_rule(Rule(["meningitis_suspected", "vomiting"], "meningitis_emergency"))
    kb.add_rule(Rule(["roseola_suspected", "poor_feeding"], "pediatrician_visit"))
    kb.add_rule(Rule(["neonatal_jaundice", "poor_feeding"], "phototherapy_needed"))

    # --- Respiratory ---
    kb.add_rule(Rule(["cough", "breathlessness"], "asthma_suspected"))
    kb.add_rule(Rule(["cough", "wheezing"], "asthma_suspected"))
    kb.add_rule(Rule(["asthma_suspected", "chest_pain"], "asthma_attack"))
    kb.add_rule(Rule(["cough", "chest_pain"], "pneumonia_suspected"))
    kb.add_rule(Rule(["pneumonia_suspected", "fever"], "pneumonia_confirmed"))
    kb.add_rule(Rule(["pneumonia_suspected", "fatigue"], "pneumonia_confirmed"))

    # --- Skin ---
    kb.add_rule(Rule(["itching", "rash"], "skin_allergy"))
    kb.add_rule(Rule(["itching", "blisters"], "chickenpox_suspected"))
    kb.add_rule(Rule(["chickenpox_suspected", "fever"], "chickenpox_confirmed"))
    kb.add_rule(Rule(["skin_patches", "numbness"], "leprosy_suspected"))
    kb.add_rule(Rule(["rash", "fever"], "viral_rash"))

    # --- UTI / Kidney ---
    kb.add_rule(Rule(["painful_urination", "fatigue"], "uti_suspected"))
    kb.add_rule(Rule(["frequent_urination", "burning"], "uti_suspected"))
    kb.add_rule(Rule(["uti_suspected", "fever"], "kidney_infection"))
    kb.add_rule(Rule(["uti_suspected", "back_pain"], "kidney_infection"))

    return kb