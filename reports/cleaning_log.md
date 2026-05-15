# Cleaning log - Healthcare Diabetes Dataset

## Source 
Kaggle : Healthcare Diabetes Dataset (Nandita Pore)

## Steps completed
- Loaded raw CSV
- Standardized column names to lowercase + trimmed whitespaces
- Dropped non-analytical identifier column ('id')
- Checked and removed duplicate rows
- Validated basic medical ranges (glucose, blood pressure, BMI, age)
- Engineered features:
  - 'age_group' (Young, Middle_aged, Senior, Elderly)
  - 'bmi_category' (Underweight, Normal, Overweight, Obese)
- Exported cleaned dataset
- Saved visualizations to 'data/raw/'