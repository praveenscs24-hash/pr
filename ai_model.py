def predict_disease(symptoms):
symptoms = symptoms.lower()


if 'fever' in symptoms and 'cough' in symptoms:
return 'Possible Viral Infection'
elif 'chest pain' in symptoms:
return 'Possible Heart Issue'
elif 'headache' in symptoms and 'vomit' in symptoms:
return 'Migraine'
else:
return 'General Consultation Required'