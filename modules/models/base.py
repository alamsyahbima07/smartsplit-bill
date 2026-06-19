from typing import TYPE_CHECKING
from abc import ABC, abstractmethod
from PIL import Image

if TYPE_CHECKING:
    from modules.data.models import ReceiptData 

class AIModel(ABC):
    @abstractmethod
    def run(self, image: Image.Image) -> "ReceiptData":
        pass