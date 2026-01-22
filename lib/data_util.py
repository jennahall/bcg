import os
import openpyxl

from lib.constants import ArticleType


def get_data(file_name: str) -> dict:
    """
    Retrieves Excel data from file_name and stores it in a dictionary. The dictionary's keys are the first column's
    row values and the values are dictionaries of the column values for that row.

    Ex:
    Input Excel file contents:
    | Name | Category | Website |
    |  A   |   Pizza  |  A.com  |
    |  B   |   Thai   |  B.com  |

    Output:
    {
        "A": { "Name": "A", "Category": "Pizza", "Website": "A.com" },
        "B": { "Name": "B", "Category": "Thai", "Website": "B.com" }
    }
    """
    if not file_name.endswith(".xlsx"):
        raise FileNotFoundError("File must be in .xlsx format")

    workbook = openpyxl.load_workbook(file_name)
    sheet = workbook.active
    data = dict()
    header = []
    for cell in list(sheet.iter_rows())[0]:
        header.append(cell.value)
    for row in sheet.iter_rows(min_row=2):
        data[row[0].value] = dict()
        for i, cell in enumerate(row):
            if type(cell.value) != 'str' or cell.value.lower() != "No Data".lower():
                data[row[0].value][header[i]] = cell.value
    return data


def get_filenames(directory: str) -> list[str]:
    list_of_xlsx_files = list(filter(lambda file: file.endswith(".xlsx"), os.listdir(directory)))
    return list_of_xlsx_files


def combine_prompt_and_data(prompt: str, article_type: ArticleType, data: str = None, city: str = None) -> str:
    if city is not None and data is not None and article_type is ArticleType.STANDARD:
        raise RuntimeError(f"Cannot specify both city and data- city:{city}, data: {data}")

    if city:
        prompt = f"{prompt}\nWrite about this city:\n{city}"
    if data:
        prompt = f"{prompt}\nUse the below data:\n{data}"
    return prompt
