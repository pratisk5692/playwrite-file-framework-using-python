from openpyxl import load_workbook


def validate_excel(file_path):

    workbook = load_workbook(file_path)

    sheet = workbook.active

    print(sheet.title)

    print(sheet.max_row)

    print(sheet.max_column)

    headers = [
        cell.value
        for cell in sheet[1]
    ]

    print(headers)