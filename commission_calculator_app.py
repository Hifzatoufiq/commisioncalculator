import streamlit as st
import io
import csv
from datetime import datetime
from streamlit_extras.metric_cards import style_metric_cards  # pip install streamlit-extras

# -------------------------------
# 🎨 PAGE CONFIGURATION
# -------------------------------
st.set_page_config(
    page_title="💰 Commission + USD→PKR Calculator",
    layout="centered",
    page_icon="💵"
)

# -------------------------------
# 🏷️ TITLE & HEADER
# -------------------------------
st.markdown(
    """
    <style>
        .main-title {
            text-align: center;
            font-size: 38px;
            font-weight: 800;
            color: #2E86C1;
        }
        .sub-title {
            text-align: center;
            color: #5D6D7E;
            font-size: 16px;
        }
        .stMetric {
            text-align: center;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown('<p class="main-title">Commission Calculator</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">USD → PKR Conversion with Commission & Downloadable Report</p>', unsafe_allow_html=True)
st.divider()

# -------------------------------
# 🧮 INPUT SECTION
# -------------------------------
col1, col2 = st.columns(2)

with col1:
    usd_amount = st.number_input("💵 Amount (USD)", min_value=0.0, value=100.0, step=1.0, format="%.2f")
    commission_percent = st.number_input("💸 Commission (%)", min_value=0.0, value=5.0, step=0.1, format="%.2f")

with col2:
    use_default = st.checkbox("Use default exchange rate", value=True)
    if use_default:
        exchange_rate = st.number_input(
            "💱 Exchange Rate (1 USD → PKR)",
            min_value=0.0,
            value=280.00,
            step=0.1,
            format="%.4f",
            help="Default rate is 280 PKR per USD. Adjust manually if needed."
        )
    else:
        exchange_rate = st.number_input("Enter custom exchange rate", min_value=0.0, value=280.00, step=0.1, format="%.4f")

st.divider()

# -------------------------------
# 🧾 CALCULATIONS
# -------------------------------
commission_usd = (commission_percent / 100.0) * usd_amount
net_usd = usd_amount - commission_usd

pkr_amount = usd_amount * exchange_rate
commission_pkr = commission_usd * exchange_rate
net_pkr = net_usd * exchange_rate

# -------------------------------
# 📊 RESULTS SECTION
# -------------------------------
st.markdown("### 💼 Results Summary")
colA, colB, colC = st.columns(3)
colA.metric("Original (USD)", f"${usd_amount:,.2f}")
colB.metric("Commission (USD)", f"${commission_usd:,.2f}", delta=f"{commission_percent:.2f}%")
colC.metric("Net (USD)", f"${net_usd:,.2f}")
style_metric_cards(border_left_color="#2E86C1", border_color="#D6EAF8", background_color="#EBF5FB")

st.markdown("### 🇵🇰 Converted to PKR")
colX, colY, colZ = st.columns(3)
colX.metric("Original (PKR)", f"₨{pkr_amount:,.2f}")
colY.metric("Commission (PKR)", f"₨{commission_pkr:,.2f}")
colZ.metric("Net (PKR)", f"₨{net_pkr:,.2f}")
style_metric_cards(border_left_color="#117A65", border_color="#ABEBC6", background_color="#EAFAF1")

st.divider()

# -------------------------------
# 📋 DETAILED BREAKDOWN
# -------------------------------
st.markdown("### 📋 Detailed Breakdown")
st.markdown(f"""
- **USD Amount:** ${usd_amount:,.2f}  
- **Commission:** {commission_percent:.2f}% → ${commission_usd:,.2f}  
- **Net USD:** ${net_usd:,.2f}  
- **Exchange Rate Used:** 1 USD = ₨{exchange_rate:,.4f}  
- **Converted Total:** ₨{pkr_amount:,.2f}  
- **Converted Commission:** ₨{commission_pkr:,.2f}  
- **Converted Net:** ₨{net_pkr:,.2f}  
""")

# -------------------------------
# 📥 CSV DOWNLOAD
# -------------------------------
def make_csv():
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([
        "timestamp", "usd_amount", "commission_percent", "commission_usd", "net_usd",
        "exchange_rate", "pkr_amount", "commission_pkr", "net_pkr"
    ])
    writer.writerow([
        datetime.utcnow().isoformat(), f"{usd_amount:.2f}", f"{commission_percent:.2f}",
        f"{commission_usd:.2f}", f"{net_usd:.2f}", f"{exchange_rate:.4f}",
        f"{pkr_amount:.2f}", f"{commission_pkr:.2f}", f"{net_pkr:.2f}"
    ])
    return output.getvalue().encode('utf-8')

csv_bytes = make_csv()
st.download_button(
    label="⬇️ Download CSV Report",
    data=csv_bytes,
    file_name=f"commission_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
    mime="text/csv",
    use_container_width=True,
    type="primary"
)

# -------------------------------
# ℹ️ FOOTER INFO
# -------------------------------
st.divider()
st.markdown(
    """
    <p style='text-align:center; color:gray;'>
    💡 Tip: You can extend this app to fetch live exchange rates using a free API like <a href="https://exchangerate.host" target="_blank">exchangerate.host</a>.  
    </p>
    """,
    unsafe_allow_html=True
)
