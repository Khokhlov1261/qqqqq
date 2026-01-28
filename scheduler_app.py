import time
import schedule


class SchedulerApp:
    def __init__(self, report_service):
        self.report_service = report_service

    def run(self, run_time: str):
        schedule.every().day.at(run_time).do(self.report_service.run)
        print("Планировщик запущен")

        while True:
            schedule.run_pending()
            time.sleep(30)