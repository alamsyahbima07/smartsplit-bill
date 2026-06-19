import os
from dataclasses import dataclass, field

import streamlit as st
from babel.numbers import get_currency_name

from modules.data import session_data
from modules.models.loader import ModelNames
from modules.utils import CURRENCY_LIST

@dataclass
class SettingsData:
    """Class that contains all settings data."""

    currency: str = field(default_factory=session_data.currency.get)
    model_name: ModelNames = field(default_factory=session_data.model_name.get)
    gemini_api_key: str | None = field(
        default_factory=lambda: os.environ.get("GOOGLE_API_KEY")
    )
    # Tambahkan field untuk Groq
    groq_api_key: str | None = field(
        default_factory=lambda: os.environ.get("GROQ_API_KEY")
    )

    def apply(self) -> None:
        """Apply the settings stored in this object."""
        session_data.currency.set(self.currency)
        if self.model_name != session_data.model_name.get():
            session_data.model.reset()
        session_data.model_name.set(self.model_name)
        
        # Simpan Gemini Key
        if self.gemini_api_key:
            os.environ["GOOGLE_API_KEY"] = self.gemini_api_key
            
        # Simpan Groq Key
        if self.groq_api_key:
            os.environ["GROQ_API_KEY"] = self.groq_api_key

def currency_settings_view(settings: SettingsData) -> SettingsData:
    currencies = list(CURRENCY_LIST.keys())
    current_idx = (
        currencies.index(settings.currency) if settings.currency in currencies else 0
    )
    selected_currency = st.selectbox(
        "Currency",
        list(CURRENCY_LIST.keys()),
        format_func=lambda x: f"{x}: {get_currency_name(x)}",
        index=current_idx,
    )
    settings.currency = selected_currency
    return settings

def model_selection_view(settings: SettingsData) -> SettingsData:
    models_options = list(ModelNames)
    current_idx = (
        models_options.index(settings.model_name)
        if settings.model_name in models_options
        else 0
    )
    selected_model = st.selectbox(
        "AI Model",
        list(models_options),
        format_func=lambda x: x.value,
        index=current_idx,
    )
    
    # Kondisional Input Key berdasarkan model yang dipilih
    if selected_model == ModelNames.GEMINI:
        settings.gemini_api_key = st.text_input(
            "Google API Key", type="password", value=settings.gemini_api_key or ""
        )
    elif selected_model == ModelNames.GROQ:
        settings.groq_api_key = st.text_input(
            "Groq API Key", type="password", value=settings.groq_api_key or ""
        )
        
    settings.model_name = selected_model
    return settings

@st.dialog("Settings")
def controller(error_msg: str | None = None) -> None:
    if error_msg is not None:
        st.error(error_msg)
    
    settings = SettingsData()
    settings = currency_settings_view(settings)
    settings = model_selection_view(settings)
    
    if st.button("Apply", key="settings_apply_button"):
        settings.apply()
        st.rerun()