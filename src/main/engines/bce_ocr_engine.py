# -*- coding: utf-8 -*-
from pathlib import Path
import base64
import requests
from main.logger_config import log
from main.settings import settings


class BaiduOcrEngine:
    def __init__(self):
        self.api_key = settings.baidu_api_key
        self.secret_key = settings.baidu_secret_key
        if not self.api_key or not self.secret_key:
            raise ValueError(
                "Baidu OCR API key and secret key must be set in settings."
            )
        self.access_token = None

    def _get_access_token(self) -> str:
        url = f"https://aip.baidubce.com/oauth/2.0/token"
        params = {
            "grant_type": "client_credentials",
            "client_id": self.api_key,
            "client_secret": self.secret_key,
        }
        try:
            resp = requests.post(url, params=params, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            token = data.get("access_token", "")
            if not token:
                # raise Exception(f"No access_token in response: {data}")
                log.error(f"No access_token in response: {data}")
                return None
            log.info("Baidu OCR access_token obtained.")
            return token
        except Exception as e:
            log.error(f"Failed to get Baidu OCR access_token: {e}")
        return None

    def ocr(self, image_path: Path) -> str:
        if not self.access_token:
            self.access_token = self._get_access_token()
        if self.access_token is None:
            log.error("Baidu OCR access_token is not available.")
            return ""
        url = f"https://aip.baidubce.com/rest/2.0/ocr/v1/general_basic?access_token={self.access_token}"
        with open(image_path, "rb") as f:
            img_data = base64.b64encode(f.read()).decode()
        headers = {"Content-Type": "application/x-www-form-urlencoded"}
        data = {"image": img_data}
        try:
            resp = requests.post(url, headers=headers, data=data, timeout=20)
            resp.raise_for_status()
            result = resp.json()
            words = [item.get("words", "") for item in result.get("words_result", [])]
            text = "\n".join(words)
            log.info(f"Baidu OCR result: {text}")
            return text
        except Exception as e:
            log.error(f"Baidu OCR failed: {e}")
            return ""


if __name__ == "__main__":
    engine = BaiduOcrEngine()
    image_path = Path("D:/MyCaptures/Capture_2962.jpg")
    result = engine.ocr(image_path)
    print(result)
