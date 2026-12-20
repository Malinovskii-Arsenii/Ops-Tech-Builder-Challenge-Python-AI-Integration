import pandas as pd
import os

FIELD_ALIASES = {
    "order_id": ["order", "order_id", "номер заказа", "order number", "заказ"],
    "vendor": ["vendor", "supplier", "поставщик"],
    "amount": ["amount", "сумма", "total", "стоимость"],
}

def normalize_column(col: str) -> str:
    col = col.strip().lower()
    for key, aliases in FIELD_ALIASES.items():
        if col in aliases:
            return key
    return None

def parse_file(file_path: str) -> list:
    ext = os.path.splitext(file_path)[-1].lower()
    if ext == ".csv":
        df = pd.read_csv(file_path)
    elif ext in [".xls", ".xlsx"]:
        df = pd.read_excel(file_path)
    else:
        raise ValueError("Unsupported file type")

    new_columns = {}
    for col in df.columns:
        norm = normalize_column(str(col))
        if norm:
            new_columns[col] = norm
    df = df.rename(columns=new_columns)
    df = df[[col for col in ['order_id', 'vendor', 'amount'] if col in df.columns]]
    return df.fillna("").to_dict(orient="records")
