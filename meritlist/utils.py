from typing import Any
from .config import ARE_AHSEC, SCIENCE_SUBJECTS,DEPARTMENTS


def normalize_text(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip().upper()

def excel_files(path: str) -> list[str]:
    import os
    return [os.path.join(path, f) for f in os.listdir(path) if f.lower().endswith(('.xlsx', '.xls'))]

def predict_stream(row: list) -> str:
    science_subjects_count = 0
    arts_subjects_count = 0
    if not row:
        return "UNKNOWN"
    print(f"Predicting stream for row: {row}\n\n\n")
    for cell in row:
        science_subjects_count += (1 if normalize_text(cell) in SCIENCE_SUBJECTS else 0)
    
    if science_subjects_count >= 3:
        predicted_stream = "SCIENCE"
    else:
        predicted_stream = "ARTS"

    return predicted_stream

def best_of_three(row:list):

    pass

def get_board(value:str) -> str:
    normalized_value = normalize_text(value)
    return "AHSEC" if normalized_value in ARE_AHSEC else "OTHERS"

def department_config_load(department:str,values) -> dict:
    for dep in DEPARTMENTS:
        pass
    return {}