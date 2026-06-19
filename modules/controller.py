"""
Main application controller that controls the whole app
"""
import time
import streamlit as st 

from modules.data import session_data
from modules.data.report_data import ReportData
from modules.models.loader import get_model
from modules.utils import SettingsError
from modules.views import (
    view_1_receipt_upload,
    view_2_assign_participants,
    view_3_report,
    view_settings,
)


def is_receipt_uploaded() -> bool:
    return session_data.receipt_data.get() is not None

def is_report_created() -> bool:
    return session_data.report.get() is not None

def get_max_page() -> int:
    max_page = 1
    if is_receipt_uploaded(): max_page += 1
    if is_report_created(): max_page += 1
    return max_page

def next_page() -> None:
    current_page = session_data.current_page.get()
    session_data.current_page.set(min(get_max_page(), current_page + 1))
    st.rerun()

def prev_page() -> None:
    current_page = session_data.current_page.get()
    session_data.current_page.set(max(1, current_page - 1))
    st.rerun()

def section_selection_view() -> None:
    current_page = session_data.current_page.get()
    page_title = {1: "Upload Your Bill", 2: "Assign Participants", 3: "Report"}[current_page]
    col1, col2, col3 = st.columns([0.5, 9, 0.5])
    with col1:
        if st.button("", key="prev_page", icon=":material/arrow_back_ios:", disabled=(current_page <= 1), type="tertiary"):
            prev_page()
    with col2:
        st.markdown(f"<h5 style='text-align: center;'>{page_title}</h5>", unsafe_allow_html=True)
    with col3:
        if st.button("", key="next_page", icon=":material/arrow_forward_ios:", disabled=(current_page >= get_max_page()), type="tertiary"):
            next_page()

def view_2_done_func() -> None:
    manager = session_data.split_manager.get()
    if manager is not None:
        session_data.report.set(ReportData.from_split_manager(manager))

# main controller
def main_view() -> None:
    model = get_model()
    section_selection_view()
    current_page = session_data.current_page.get()

    # Eksekusi Controller halaman saat ini dengan konversi bool paksa
    should_go_next = False
    
    if current_page == 1:
        res = view_1_receipt_upload.controller(model.run)
        should_go_next = bool(res) if res is not None else False
    
    elif current_page == 2:
        res = view_2_assign_participants.controller()
        should_go_next = bool(res) if res is not None else False
        if should_go_next:
            view_2_done_func()
    
    elif current_page == 3:
        view_3_report.controller(session_data.report.get())
        should_go_next = False 

    # Navigasi aman
    if should_go_next:
        time.sleep(1)
        next_page()

def controller():
    st.title("Split Your Bill")
    author_col, settings_col = st.columns([5, 5])
    with author_col:
        st.markdown("Assignment 51")
    with settings_col, st.container(horizontal_alignment="right"):
        if st.button("", key="settings_button", icon=":material/settings:", type="tertiary"):
            view_settings.controller()
    try:
        main_view()
    except SettingsError as err:
        view_settings.controller(str(err))