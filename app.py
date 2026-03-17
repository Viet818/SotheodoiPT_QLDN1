import streamlit as st
import pandas as pd
import os
from datetime import date

# Set page config
st.set_page_config(page_title="Sổ Theo Dõi Phiếu Trình", layout="wide")

# Custom CSS to match the UI in the image
st.markdown("""
    <style>
    /* Global font set to Times New Roman */
    html, body, [class*="st-"], .main, .stApp, .title-text, .header-info, .styled-table {
        font-family: "Times New Roman", Times, serif !important;
    }
    .main {
        background-color: #e8f0e4;
    }
    .stApp {
        background-color: #e8f0e4;
    }
    .title-text {
        color: #000;
        font-weight: bold;
        text-align: center;
        margin-bottom: 0px;
    }
    .header-info {
        text-align: left;
        font-size: 14px;
        font-weight: normal;
    }
    /* Button Styles */
    div.stButton > button {
        background-color: transparent;
        border: none;
        font-weight: bold;
        font-size: 16px;
        padding: 0px;
        font-family: "Times New Roman", Times, serif !important;
    }
    div.stButton > button:hover {
        background-color: #d0e0c0;
        border-radius: 5px;
    }
    .btn-save button { color: #0066cc !important; }
    .btn-modify button { color: #2e7d32 !important; }
    .btn-delete button { color: #c62828 !important; }
    .btn-reset button { color: #7b1fa2 !important; }
    .btn-exit button { color: #ef6c00 !important; }
    .btn-confirm-reset button { color: #ffffff !important; background-color: #d32f2f !important; border-radius: 4px; padding: 5px 15px; }
    .btn-confirm-reset button:hover { background-color: #b71c1c !important; }
    
    .btn-excel button {
        background-color: #8bc34a !important;
        color: black !important;
        padding: 5px 15px !important;
        border-radius: 0px !important;
        font-size: 14px !important;
    }
    
    /* Table Styling */
    .styled-table {
        width: 100%;
        border-collapse: collapse;
        margin: 25px 0;
        font-size: 1.1em;
        min-width: 400px;
        box-shadow: 0 0 20px rgba(0, 0, 0, 0.1);
    }
    .styled-table thead tr {
        background-color: #f2f2f2;
        color: #d32f2f;
        text-align: left;
        font-weight: bold;
        border: 1px solid #000;
    }
    .styled-table th, .styled-table td {
        padding: 12px 15px;
        border: 1px solid #000;
    }
    /* Input field styling */
    .stTextInput input, .stTextArea textarea, .stDateInput div[data-baseweb="input"] input, .stDateInput input {
        border: none !important;
        font-size: 1.5rem !important;
        font-family: "Times New Roman", Times, serif !important;
    }
    
    div[data-baseweb="input"] {
        border: 1px solid #000 !important;
        border-radius: 4px !important;
        padding: 5px 10px !important;
        height: 60px !important; /* Fixed height for consistency */
        display: flex !important;
        align-items: center !important;
    }

    /* Target the date input specifically to ensure it fills height */
    .stDateInput div[data-baseweb="input"] {
        height: 60px !important;
    }

    /* Label font size adjustment */
    .stTextInput label, .stDateInput label {
        font-size: 1.2rem !important;
        font-weight: bold !important;
        margin-bottom: 5px !important;
        display: block !important;
        height: 30px !important; /* Ensure labels have same height */
    }
    /* Center all images */
    .stImage {
        display: flex;
        justify-content: center;
    }
    </style>
    """, unsafe_allow_html=True)

# Data storage setup
DATA_FILE = "data.csv"

def load_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    else:
        return pd.DataFrame(columns=[
            "SỐ THỨ TỰ", "SỐ PHIẾU TRÌNH", "NGÀY TRÌNH", 
            "NỘI DUNG TRÌNH", "CÔNG CHỨC TRÌNH", "GHI CHÚ"
        ])

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

# Initialize Session State
if 'df' not in st.session_state:
    st.session_state.df = load_data()

if 'edit_index' not in st.session_state:
    st.session_state.edit_index = None

# UI Header
# 1. Top text (Tax Sector)
st.markdown('<p class="header-info">THUẾ CƠ SỞ 18 THÀNH PHỐ HỒ CHÍ MINH<br><b style="white-space: nowrap;">TỔ QUẢN LÝ HỖ TRỢ DOANH NGHIỆP SỐ 1</b></p>', unsafe_allow_html=True)

# 2. Logo and Title (Below top text)
if os.path.exists("logo.png"):
    # Centering the image using sub-columns
    col_a, col_b, col_c = st.columns([1, 1, 1])
    with col_b:
        st.image("logo.png", width=80)

st.markdown('<h2 class="title-text">SỔ THEO DÕI PHIẾU TRÌNH</h2>', unsafe_allow_html=True)

# Form for entry
with st.container():
    st.write("---")
    # All fields on one row
    c1, c2, c3, c4, c5 = st.columns([1.5, 1.5, 3, 2, 2])
    
    with c1:
        so_phieu = st.text_input("Số phiếu trình", key="input_so_phieu")
    with c2:
        ngay_trinh = st.date_input("Ngày trình", value=date.today(), key="input_ngay")
    with c3:
        noi_dung = st.text_input("Nội dung trình", key="input_noi_dung")
    with c4:
        cong_chuc = st.text_input("Công chức trình", key="input_cong_chuc")
    with c5:
        ghi_chu = st.text_input("Ghi chú", key="input_ghi_chu")

# Buttons Bar
st.write("---")
btn_col1, btn_col2, btn_col3, btn_col4, btn_col5, btn_col6 = st.columns(6)

# Row Selection for Modify and Delete
selected_row = st.selectbox("Chọn dòng để Sửa/Xóa (SỐ THỨ TỰ)", 
                           options=["None"] + st.session_state.df["SỐ THỨ TỰ"].tolist(),
                           key="select_row")

with btn_col1:
    st.markdown('<div class="btn-save">', unsafe_allow_html=True)
    save_btn = st.button("SAVE", key="save")
    st.markdown('</div>', unsafe_allow_html=True)
    if save_btn:
        if so_phieu:
            new_row = {
                "SỐ THỨ TỰ": len(st.session_state.df) + 1,
                "SỐ PHIẾU TRÌNH": so_phieu,
                "NGÀY TRÌNH": ngay_trinh.strftime("%d/%m/%Y"),
                "NỘI DUNG TRÌNH": noi_dung,
                "CÔNG CHỨC TRÌNH": cong_chuc,
                "GHI CHÚ": ghi_chu
            }
            st.session_state.df = pd.concat([st.session_state.df, pd.DataFrame([new_row])], ignore_index=True)
            save_data(st.session_state.df)
            st.success("Đã lưu thành công!")
            st.rerun()
        else:
            st.error("Vui lòng nhập 'Số phiếu trình'")

with btn_col2:
    st.markdown('<div class="btn-modify">', unsafe_allow_html=True)
    modify_btn = st.button("MODIFY", key="modify")
    st.markdown('</div>', unsafe_allow_html=True)
    if modify_btn:
        if selected_row != "None":
            idx = st.session_state.df[st.session_state.df["SỐ THỨ TỰ"] == selected_row].index[0]
            st.session_state.df.at[idx, "SỐ PHIẾU TRÌNH"] = so_phieu
            st.session_state.df.at[idx, "NGÀY TRÌNH"] = ngay_trinh.strftime("%d/%m/%Y")
            st.session_state.df.at[idx, "NỘI DUNG TRÌNH"] = noi_dung
            st.session_state.df.at[idx, "CÔNG CHỨC TRÌNH"] = cong_chuc
            st.session_state.df.at[idx, "GHI CHÚ"] = ghi_chu
            save_data(st.session_state.df)
            st.success(f"Đã cập nhật dòng số {selected_row}!")
            st.rerun()
        else:
            st.warning("Vui lòng chọn một dòng để sửa.")

with btn_col3:
    st.markdown('<div class="btn-delete">', unsafe_allow_html=True)
    delete_btn = st.button("DELETE", key="delete")
    st.markdown('</div>', unsafe_allow_html=True)
    if delete_btn:
        if selected_row != "None":
            st.session_state.df = st.session_state.df[st.session_state.df["SỐ THỨ TỰ"] != selected_row]
            # Resequence SỐ THỨ TỰ
            st.session_state.df["SỐ THỨ TỰ"] = range(1, len(st.session_state.df) + 1)
            save_data(st.session_state.df)
            st.success(f"Đã xóa dòng số {selected_row}!")
            st.rerun()
        else:
            st.warning("Vui lòng chọn một dòng để xóa.")

if 'confirm_reset' not in st.session_state:
    st.session_state.confirm_reset = False

with btn_col4:
    st.markdown('<div class="btn-reset">', unsafe_allow_html=True)
    reset_btn = st.button("RESET", key="reset")
    st.markdown('</div>', unsafe_allow_html=True)
    if reset_btn:
        st.session_state.confirm_reset = True

with btn_col5:
    st.markdown('<div class="btn-exit">', unsafe_allow_html=True)
    exit_btn = st.button("EXIT", key="exit")
    st.markdown('</div>', unsafe_allow_html=True)
    if exit_btn:
        st.info("Để thoát, vui lòng đóng tab trình duyệt.")

# Confirmation dialog for RESET
if st.session_state.confirm_reset:
    st.write("---")
    st.warning("⚠️ Bạn có chắc chắn muốn reset dữ liệu nhập liệu không?")
    conf_c1, conf_c2 = st.columns([1, 5])
    with conf_c1:
        st.markdown('<div class="btn-confirm-reset">', unsafe_allow_html=True)
        if st.button("Xác nhận RESET"):
            # Clear specific session state keys to reset inputs
            for key in ["input_so_phieu", "input_noi_dung", "input_cong_chuc", "input_ghi_chu"]:
                if key in st.session_state:
                    st.session_state[key] = ""
            st.session_state["input_ngay"] = date.today()
            st.session_state.confirm_reset = False
            st.success("Đã reset dữ liệu thành công!")
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    with conf_c2:
        if st.button("Hủy"):
            st.session_state.confirm_reset = False
            st.rerun()

with btn_col6:
    st.markdown('<div class="btn-excel">', unsafe_allow_html=True)
    import io
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine='xlsxwriter') as writer:
        st.session_state.df.to_excel(writer, index=False, sheet_name='Sheet1')
    
    st.download_button(
        label="TẢI FILE EXCEL",
        data=buffer.getvalue(),
        file_name="so_theo_doi_phieu_trinh.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        key="excel"
    )
    st.markdown('</div>', unsafe_allow_html=True)

# Display Table
st.write("---")
# Use a static-looking table with CSS to match the style
table_html = st.session_state.df.to_html(index=False, classes="styled-table")
st.markdown(table_html, unsafe_allow_html=True)
