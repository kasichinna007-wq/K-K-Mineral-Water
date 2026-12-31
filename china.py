import streamlit as st
import pandas as pd
import os
import urllib.parse
from datetime import datetime

# --- మీ వాటర్ ప్లాంట్ సెట్టింగ్స్ ---
OWNER_WHATSAPP = "919182800121"  # ఇక్కడ '91' తో కలిపి మీ WhatsApp నంబర్ ఇవ్వండి
CAN_PRICE = 30
COOL_CAN_PRICE = 40
CSV_FILE = "orders.csv"

st.set_page_config(page_title="K&K Mineral Water - ఆన్‌లైన్ ఆర్డర్", page_icon="💧")

st.title("💧 K&K Mineral Water")
st.subheader("స్వచ్ఛమైన మినరల్ వాటర్ - ఆన్‌లైన్ క్యాన్ డెలివరీ")

# సైడ్‌బార్‌లో ఓనర్ కోసం పాత ఆర్డర్లు చూసే ఆప్షన్
with st.sidebar:
    st.header("📋 ప్లాంట్ ఓనర్ మెనూ")
    if os.path.exists(CSV_FILE):
        df_orders = pd.read_csv(CSV_FILE)
        st.write(f"**మొత్తం ఆర్డర్లు:** {len(df_orders)}")
        st.dataframe(df_orders)
        with open(CSV_FILE, "rb") as f:
            st.download_button("📥 Excel/CSV డౌన్‌లోడ్ చేయండి", f, file_name="KK_Water_Orders.csv")
    else:
        st.info("ఇంకా ఆర్డర్లు ఏవీ నమోదు కాలేదు.")

st.write("---")

# 1. కస్టమర్ వివరాలు
st.header("1. మీ వివరాలు నమోదు చేయండి")
name = st.text_input("కస్టమర్ పేరు:")
phone = st.text_input("ఫోన్ నంబర్:")
address = st.text_area("డెలివరీ అడ్రస్:")

# 2. ఆర్డర్ వివరాలు
st.header("2. వాటర్ క్యాన్లు ఎంచుకోండి")
col1, col2 = st.columns(2)

with col1:
    normal_cans = st.number_input(f"నార్మల్ 20L క్యాన్లు (₹{CAN_PRICE}/క్యాన్):", min_value=0, max_value=50, value=1)

with col2:
    cool_cans = st.number_input(f"కూలింగ్ 20L క్యాన్లు (₹{COOL_CAN_PRICE}/క్యాన్):", min_value=0, max_value=50, value=0)

total_amount = (normal_cans * CAN_PRICE) + (cool_cans * COOL_CAN_PRICE)

st.write("---")
st.subheader(f"మొత్తం బిల్లు: ₹{total_amount}")

# ఆర్డర్ బటన్
if st.button("ఆర్డర్ కన్ఫర్మ్ చేయండి ✅"):
    if not name or not phone or not address:
        st.error("దయచేసి మీ పేరు, ఫోన్ నంబర్ మరియు అడ్రస్ పూర్తిగా నింపండి!")
    elif normal_cans == 0 and cool_cans == 0:
        st.warning("కనీసం ఒక్క వాటర్ క్యాన్ అయినా ఎంచుకోండి!")
    else:
        order_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")
        
        # 1. CSV/Excel ఫైల్‌లో ఆర్డర్ సేవ్ చేయడం
        new_order = pd.DataFrame([{
            "తేదీ & సమయం": order_time,
            "పేరు": name,
            "ఫోన్": phone,
            "నార్మల్ క్యాన్లు": normal_cans,
            "కూలింగ్ క్యాన్లు": cool_cans,
            "మొత్తం బిల్లు (₹)": total_amount,
            "అడ్రస్": address
        }])
        
        if os.path.exists(CSV_FILE):
            new_order.to_csv(CSV_FILE, mode="a", header=False, index=False)
        else:
            new_order.to_csv(CSV_FILE, mode="w", header=True, index=False)

        st.success(f"ధన్యవాదాలు {name} గారు! మీ ఆర్డర్ సేవ్ అయింది.")

        # 2. WhatsApp మెసేజ్ లింక్ తయారు చేయడం
        wa_message = (
            f"*కొత్త వాటర్ క్యాన్ ఆర్డర్ - K&K Mineral Water*\n"
            f"📅 తేదీ: {order_time}\n"
            f"👤 పేరు: {name}\n"
            f"📞 ఫోన్: {phone}\n"
            f"💧 నార్మల్ క్యాన్లు: {normal_cans}\n"
            f"❄️ కూలింగ్ క్యాన్లు: {cool_cans}\n"
            f"💰 మొత్తం బిల్లు: ₹{total_amount}\n"
            f"📍 అడ్రస్: {address}"
        )
        encoded_msg = urllib.parse.quote(wa_message)
        wa_url = f"https://wa.me/{OWNER_WHATSAPP}?text={encoded_msg}"

        st.link_button("📲 WhatsApp లో ఆర్డర్ వివరాలు పంపండి", wa_url)
