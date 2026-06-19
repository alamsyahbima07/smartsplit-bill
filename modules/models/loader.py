from enum import Enum
from typing import Type

from modules.data import session_data
from modules.utils import SettingsError

from .base import AIModel
from .gemini import GeminiModel
from .donut import DonutModel
from .groq_model import GroqModel 

class ModelNames(Enum):
    """Available model names."""
    GEMINI = "Gemini"
    DONUT = "Donut"
    GROQ = "Groq"

# Semua model di sini 
MODELS_LOADER: dict[ModelNames, Type[AIModel]] = {
    ModelNames.GEMINI: GeminiModel,
    ModelNames.DONUT: DonutModel,
    ModelNames.GROQ: GroqModel
}

def get_model() -> AIModel:
    """Get receipt reader model based on session data."""
    # 1. Cek apakah model sudah ada di session
    model = session_data.model.get()
    if model is not None:
        return model

    # 2. Jika belum, ambil nama model dari settings
    model_name_str = session_data.model_name.get()
    
    # Konversi string ke Enum
    try:
        model_enum = ModelNames(model_name_str)
    except ValueError:
        raise SettingsError(f"Model name is not recognized: {model_name_str}")

    # 3. Load model baru dan simpan ke session
    if model_enum not in MODELS_LOADER:
        raise SettingsError(f"Model {model_name_str} is not implemented in loader.")
        
    model = MODELS_LOADER[model_enum]()
    session_data.model.set(model)
    return model