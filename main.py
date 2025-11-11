import pandas as pd


def extract_excel_info(file_path):
    # Load the Excel file
    df = pd.read_excel(file_path)
    print("Columns:", df.columns.tolist())
    print("First 5 rows:")
    print(df.head())

if __name__ == "__main__":
    # Example usage: replace 'example.xlsx' with your file
    excel_file = "example.xlsx"
    extract_excel_info(excel_file)
