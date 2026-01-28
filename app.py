from config import (
    NAME, CREDS_FILE, SPREADSHEET_URL,
    FORM_URL, RUN_TIME, STORE_MAP
)

from google_sheets import GoogleSheetService
from google_forms import GoogleFormService
from report_service import ReportService
from scheduler_app import SchedulerApp


def main():
    sheets = GoogleSheetService(CREDS_FILE, SPREADSHEET_URL)
    forms = GoogleFormService(FORM_URL)

    report = ReportService(
        sheet_service=sheets,
        form_service=forms,
        name=NAME,
        store_map=STORE_MAP
    )
    SchedulerApp(report).run(RUN_TIME)


if __name__ == "__main__":
    main()