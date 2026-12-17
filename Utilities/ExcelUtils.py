
from openpyxl import load_workbook
from pathlib import Path


class ExcelUtils:

    @staticmethod
    def read_login_data():

        file_path = (
            Path(__file__).resolve().parent.parent
            / "TestData"
            / "TestData.xlsx"
        )

        workbook = load_workbook(file_path, data_only=True)
        sheet = workbook.active

        user_id = sheet["B2"].value
        password = sheet["B3"].value

        workbook.close()

        if not user_id or not password:
            raise ValueError("Login credentials are missing in Excel")

        return str(user_id), str(password)
