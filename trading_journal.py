import streamlit as st
import pandas as pd
from datetime import datetime, date
import os

st.set_page_config(page_title="Coach Opor Trading Journal", layout="wide", page_icon="📈")

# Header
st.title("📊 Coach Opor Trading Journal")
st.markdown("**บันทึกการเทรดรายวัน + ปฏิทิน + สถิติ**")

# Load or create data
DATA_FILE = "journal_data.csv"

if os.path.exists(DATA_FILE):
    df = pd.read_csv(DATA_FILE)
else:
    df = pd.DataFrame(columns=["Date", "Net_PnL", "Trades", "Winrate", "What_Went_Well", "What_To_Improve"])

df["Date"] = pd.to_datetime(df["Date"]).dt.date

# Sidebar Calendar
st.sidebar.header("📅 เลือกวันที่")
selected_date = st.sidebar.date_input("วันที่", date.today())

# Main Form
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader(f"บันทึกวันที่ {selected_date}")
    net_pnl = st.number_input("กำไร/ขาดทุนสุทธิ (USD)", value=0.0, step=10.0)
    trades = st.number_input("จำนวนเทรด", value=0, min_value=0, step=1)
    winrate = st.slider("Winrate (%)", 0, 100, 50)
    
    what_went_well = st.text_area("✅ สิ่งที่ทำได้ดีวันนี้", height=150, placeholder="เช่น Pattern W ทำงานดี, รอ Confirmation ชัดเจน...")
    
    what_to_improve = st.text_area("🔧 สิ่งที่ต้องพัฒนา", height=150, placeholder="เช่น ยังรีบเข้าเร็วเกิน, SL กว้างไป...")

with col2:
    if st.button("💾 บันทึกข้อมูลวันนี้", type="primary", use_container_width=True):
        new_row = {
            "Date": selected_date,
            "Net_PnL": net_pnl,
            "Trades": trades,
            "Winrate": winrate,
            "What_Went_Well": what_went_well,
            "What_To_Improve": what_to_improve
        }
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        df.to_csv(DATA_FILE, index=False)
        st.success(f"บันทึกข้อมูลวันที่ {selected_date} เรียบร้อย!")

# Statistics
st.subheader("📈 สถิติรวม")
if not df.empty:
    total_pnl = df["Net_PnL"].sum()
    total_trades = df["Trades"].sum()
    avg_winrate = df["Winrate"].mean()
    
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("กำไรรวม", f"${total_pnl:,.2f}", delta=None)
    col_b.metric("เทรดทั้งหมด", total_trades)
    col_c.metric("Winrate เฉลี่ย", f"{avg_winrate:.1f}%")
    
    # Calendar view
    st.subheader("ปฏิทินสรุป")
    calendar_df = df.copy()
    calendar_df["Color"] = calendar_df["Net_PnL"].apply(lambda x: "🟢" if x > 0 else "🔴")
    st.dataframe(calendar_df[["Date", "Color", "Net_PnL", "Winrate"]], use_container_width=True)

# History
st.subheader("📜 ประวัติทั้งหมด")
st.dataframe(df.sort_values("Date", ascending=False), use_container_width=True)

# Export
if st.button("📥 Export เป็น CSV"):
    st.download_button("ดาวน์โหลดไฟล์ CSV", df.to_csv(index=False), "trading_journal.csv", "text/csv")