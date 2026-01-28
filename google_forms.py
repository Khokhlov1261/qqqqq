import requests
from bs4 import BeautifulSoup


class GoogleFormService:
    def __init__(self, form_url: str):
        self.form_url = form_url
        self.fbzx = self._fetch_fbzx()

    def _fetch_fbzx(self) -> str:
        response = requests.get(self.form_url)
        if response.status_code != 200:
            raise RuntimeError("Не удалось загрузить форму")

        soup = BeautifulSoup(response.text, "html.parser")
        fbzx = soup.find("input", {"name": "fbzx"})
        if not fbzx:
            raise RuntimeError("fbzx не найден")

        return fbzx["value"]

    def send(self, data: dict) -> bool:
        data["fbzx"] = self.fbzx
        return requests.post(self.form_url, data=data).status_code == 200