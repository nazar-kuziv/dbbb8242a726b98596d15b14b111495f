import pandas
import re


def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str) -> pandas.DataFrame:
    if isinstance(df, pandas.DataFrame) and isinstance(role, str) and isinstance(new_column, str):
        if is_role_valid(role) and is_label_valid(new_column.strip()) and is_df_labels_valid(df):
            try:
                df_copy = df.copy()
                return df_copy.eval(f"{new_column.strip()} = {role}")
            except Exception as e:
                return pandas.DataFrame([])
    return pandas.DataFrame([])


def is_df_labels_valid(df: pandas.DataFrame) -> bool:
    invalid_columns = [
        col for col in df.columns
        if not is_label_valid(col)
    ]
    return not invalid_columns


def is_role_valid(role: str) -> bool:
    role_pattern = r'^\s*[a-zA-Z_]+\s*[+*-]\s*[a-zA-Z_]+\s*$'
    return re.fullmatch(role_pattern, role)


def is_label_valid(label: str) -> bool:
    column_label_pattern = r'^[a-zA-Z_]+$'
    return re.fullmatch(column_label_pattern, label)
