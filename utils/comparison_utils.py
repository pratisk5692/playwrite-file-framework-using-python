import pandas as pd


def compare_excel_files(
        file1,
        file2
):

    df1 = pd.read_excel(file1)

    df2 = pd.read_excel(file2)

    if df1.equals(df2):

        return "PASS"

    else:

        return "FAIL"