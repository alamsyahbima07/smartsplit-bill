import os
from PIL import Image
from groq import Groq
from modules.models.base import AIModel
from modules.data.models import ReceiptData

class GroqModel(AIModel):
    def __init__(self):
        # Pastikan GROQ_API_KEY sudah diset di .env
        self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

    def run(self, image: Image.Image) -> ReceiptData:
        # 1. Di sini melakukan proses pengiriman gambar ke Groq
        # 2. Parsing hasil response JSON-nya menjadi objek ReceiptData
        # 3. Kembalikan objek tersebut
        pass