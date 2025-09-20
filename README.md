# Diabetes Prediction using RandomForest

## Overview
This project predicts whether a patient has diabetes based on health parameters using a RandomForestClassifier.

- Dataset: synthetic diabetes-like dataset (768 samples, 8 features)
- Model: RandomForestClassifier (100 trees)
- Test Accuracy: 82.5%
- AUC ROC: 0.923

## Folder Structure
```
diabetes_project_final/
├─ README.md
├─ requirements.txt
├─ model/
│  └─ model.pkl
├─ outputs/
│  ├─ confusion_matrix.png
│  ├─ roc_curve.png
│  └─ feature_importances.png
```

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Predict on new data:
   ```bash
   python predict.py
   ```

## Key Results
- Accuracy: 82.5%
- ROC AUC: 0.923
- Feature importance plot highlights most relevant health indicators.
