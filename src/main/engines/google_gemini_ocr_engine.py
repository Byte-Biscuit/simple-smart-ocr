# -*- coding: utf-8 -*-
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableLambda
from pathlib import Path
import base64
from main.logger_config import log
from main.settings import settings


class GeminiOcrEngine(object):
    def get_chain(self):
        llm = ChatGoogleGenerativeAI(
            model=settings.google_llm_model,
            google_api_key=settings.google_api_key,
            temperature=0.2,
            max_retries=0,
            timeout=settings.ocr_timeout_seconds,
        )
        return (
            RunnableLambda(self.build_message)
            | (lambda content: [HumanMessage(content=content)])
            # | RunnableLambda(lambda msgs: (log.info(f"LLM body: {msgs}"), msgs)[1])
            | llm
            | (lambda resp: resp.content)
        )

    def build_message(self, image_path: Path):
        with open(image_path, "rb") as fp:
            image_data = fp.read()
        image_size_kb = len(image_data) / 1024
        log.info(f"Read image: {image_path}, size: {image_size_kb:.2f} KB")
        return [
            {
                "type": "text",
                "text": "Please recognize all the text in this image and return ONLY the plain text content. Do NOT use any markdown formatting, code blocks, or special symbols like ```text, ```, **, *, etc. Try to preserve the original text layout using spaces and newlines. Return the recognized text exactly as it appears in the image without any additional formatting or explanations.",
            },
            {
                "type": "image_url",
                "image_url": {
                    "url": f"data:image/jpeg;base64,{base64.b64encode(image_data).decode()}"
                },
            },
        ]

    def ocr(self, image_path: Path) -> str:
        try:
            result = self.get_chain().invoke(input=image_path)
            log.info(f"OCR result: {result}")
            return result
        except Exception as e:
            log.error(f"OCR failed:", exc_info=True)
            return ""


if __name__ == "__main__":
    image_path = Path("D:\\MyCaptures\\Capture_2449.jpg")
    ocr_engine1 = GeminiOcrEngine()
    # ocr_engine2 = GeminiOcrEngine()
    # print(f"ocr_engine1 id: {id(ocr_engine1)}")
    # print(f"ocr_engine2 id: {id(ocr_engine2)}")
    # print(ocr_engine1 is ocr_engine2)  # This will print True, showing singleton
    result = ocr_engine1.ocr(image_path)
    # time.sleep(20)
    print(result)
