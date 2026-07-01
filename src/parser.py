import pandas as pd

def parse_csv(path):
    df = pd.read_csv(path)
    return df.iloc[0].to_dict()

def parse_resume(path):
    with open(path, "r", encoding="utf-8") as file:
        return file.read()