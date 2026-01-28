import gspread
from datetime import datetime

from dateutil.utils import today
from oauth2client.service_account import ServiceAccountCredentials


class GoogleSheetService:
    def __init__(self, creds_file: str, spreadsheet_url: str):
        self.client = self._authorize(creds_file)
        self.spreadsheet = self.client.open_by_url(spreadsheet_url)

    @staticmethod
    def _authorize(creds_file: str):
        scope = [
            "https://spreadsheets.google.com/feeds",
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive.file",
        ]
        creds = ServiceAccountCredentials.from_json_keyfile_name(creds_file, scope)
        return gspread.authorize(creds)


    def worksheet(self, title: str):
        return self.spreadsheet.worksheet(title)

    @staticmethod
    def search_today(sheet, role: str, column_index: int):
        today = datetime.today().strftime("%d.%m.%Y")
        rows = sheet.get_all_values()
        return [
            row for row in rows
            if row[0] == today and row[column_index] == role
        ]
