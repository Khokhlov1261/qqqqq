from datetime import datetime


class ReportService:
    def __init__(self, sheet_service, form_service, name, store_map):
        self.sheet_service = sheet_service
        self.form_service = form_service
        self.name = name
        self.store_map = store_map

    @staticmethod
    def _clean(value: str) -> int:
        return int(str(value).replace("\xa0", "").replace(" ", "").strip())

    def _find_sheet(self):
        for title in ("2", "3", "4"):
            sheet = self.sheet_service.worksheet(title)
            rows = self.sheet_service.search_today(sheet, self.name, 1)
            if rows:
                return sheet, rows
        raise RuntimeError("Лист с данными не найден")

    def run(self):
        print("=== Запуск отчёта ===")

        sheet, rows = self._find_sheet()
        today = datetime.today().strftime("%d.%m.%Y")
        day, month, year = today.split(".")

        row = rows[0]
        check, start, end, store_code = row[3].split(",")

        cash = self._clean(row[4])
        terminal = self._clean(row[7])
        qr = self._clean(row[9])
        wallet = self._clean(row[6])

        inkass_rows = self.sheet_service.search_today(sheet, "Инкасс/Внесение", 2)
        inkass = inkass_type = who = ""

        if inkass_rows:
            i = inkass_rows[0]
            inkass = self._clean(i[5])
            inkass_type = i[3]
            who = i[1]

        terminal_1c = terminal + qr
        store_name = self.store_map.get(store_code, "Неизвестно")

        form_data = {
            "entry.1834620662_day": day,
            "entry.1834620662_month": month,
            "entry.1834620662_year": year,
            "entry.1390867807_hour": start,
            "entry.948603546_hour": end,
            "entry.62903313": store_name,
            "entry.1314851336": self.name,
            "entry.417024138": cash,
            "entry.1622716671": cash,
            "entry.898291640": terminal_1c,
            "entry.1691390490": terminal,
            "entry.53970266": wallet,
            "entry.1408529044": qr,
            "entry.1488218029": inkass,
            "entry.527465824": inkass_type,
            "entry.536482182": who,
            "fvv": "1",
        }

        if check == "отправить":
            print("Отправка формы...")
            print("Успех" if self.form_service.send(form_data) else "Ошибка")
        else:
            print("Команды отправить нет")