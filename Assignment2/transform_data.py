import pandas as pd 

def convert_excel_to_csv(file: str, file_name: str):
    all_sheets = pd.read_excel(file, sheet_name=None)
    sheets = all_sheets.keys()
    for sheet_name in sheets:
        sheet = pd.read_excel(file,sheet_name=sheet_name)
        sheet.to_csv(f"data/{sheet_name}_{file_name}",index=None, header=True)

if __name__ == "__main__":
    convert_excel_to_csv("data/Census at School - United States.xlsx", "census_at_school.csv")

