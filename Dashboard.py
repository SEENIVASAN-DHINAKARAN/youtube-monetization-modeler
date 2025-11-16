import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.express as px
from io import BytesIO

# ====================================================
# PAGE CONFIG
# ====================================================
st.set_page_config(
    page_title="YouTube Monetization Modeler",
    page_icon="🎬",
    layout="wide"
)

# ====================================================
# CUSTOM CSS
# ====================================================
st.markdown("""
<style>
    .title {font-size:42px; text-align:center; font-weight:700; color:#1A73E8;}
    .subtitle {text-align:center; font-size:18px; color:#555; margin-bottom:20px;}
    .stButton>button {
        background-color:#1A73E8; color:white; border:none; 
        padding:10px; border-radius:8px; font-size:16px;
    }
    .stButton>button:hover {background-color:#1557b0;}
</style>
""", unsafe_allow_html=True)

# ====================================================
# LOAD MODEL
# ====================================================
@st.cache_resource
def load_model():
    with open("best_youtube_model.pkl", "rb") as f:
        return pickle.load(f)

try:
    model = load_model()
except Exception as e:
    st.error("❌ Could not load 'best_youtube_model.pkl'. Make sure the file is inside this folder.")
    st.code(str(e))
    st.stop()

# ➤ Initialize session prediction history
if "history" not in st.session_state:
    st.session_state.history = []

# ====================================================
# HEADER
# ====================================================
st.markdown("<h1 class='title'>🎬 YouTube Monetization Modeler</h1>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Predict Revenue • Download Reports • Analyze Key Factors</div>", unsafe_allow_html=True)
st.write("---")

# ====================================================
# TABS
# ====================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "🏠 Home", 
    "💰 Predict Revenue",
    "📊 Important Factors", 
    "📈 Revenue Insights"
])

# ====================================================
# TAB 1 — HOME
# ====================================================
with tab1:
    st.subheader("📌 Overview")
    st.write("""
    This tool predicts **YouTube Ad Revenue** using a trained Machine Learning model.

    It considers:
    - Views, Likes, Comments  
    - Watch Time & Audience Retention  
    - Subscribers  
    - Category, Device, Country  
    - Engagement Rates  
    - Watch-time Efficiency  
    """)

# ====================================================
# TAB 2 — PREDICTION
# ====================================================
with tab2:
    st.header("💰 Predict Ad Revenue")

    col1, col2 = st.columns(2)

    with col1:
        views = st.number_input("Views", 0, value=1000)
        likes = st.number_input("Likes", 0, value=120)
        comments = st.number_input("Comments", 0, value=40)
        watch_time = st.number_input("Watch Time (minutes)", 0, value=500)

    with col2:
        video_length = st.number_input("Video Length (minutes)", 1, value=10)
        subscribers = st.number_input("Subscribers", 0, value=5000)
        category = st.selectbox("Category", [
            "Education", "Music", "Technology", 
            "Gaming", "Lifestyle", "Entertainment"
        ])
        device = st.selectbox("Device", ["Mobile", "Desktop", "Tablet", "TV"])
        country = st.selectbox("Country", ["USA", "India", "UK", "Canada", "Australia"])

    if st.button("🚀 Predict Revenue"):
        df = pd.DataFrame([{
            "views": views,
            "likes": likes,
            "comments": comments,
            "watch_time_minutes": watch_time,
            "video_length_minutes": video_length,
            "subscribers": subscribers,
            "category": category,
            "device": device,
            "country": country,

            # engineered
            "engagement_rate": (likes + comments) / max(views, 1),
            "like_rate": likes / max(views, 1),
            "comment_rate": comments / max(views, 1),
            "watch_time_per_view": watch_time / max(views, 1),
            "views_per_minute": views / max(video_length, 1),
            "retention_estimate": watch_time / max(video_length, 1),
            "subs_per_view": subscribers / max(views, 1),
            "views_vs_subs": views / max(subscribers, 1),
            "month": 1, "day_of_week": 1, "year": 2024,
            "day": 1, "week_of_year": 1, "quarter": 1
        }])

        revenue = float(model.predict(df)[0])
        st.success(f"💰 **Predicted Revenue: ${revenue:,.2f} USD**")

        # save to history
        record = df.copy()
        record["revenue"] = revenue
        st.session_state.history.append(record.iloc[0].to_dict())

    if len(st.session_state.history) > 0:
        st.subheader("📜 Prediction History")
        history_df = pd.DataFrame(st.session_state.history)
        st.dataframe(history_df, use_container_width=True)

        excel_buffer = BytesIO()
        history_df.to_excel(excel_buffer, index=False, engine='openpyxl')

        st.download_button(
            label="⬇ Download Excel Report",
            data=excel_buffer.getvalue(),
            file_name="youtube_revenue_report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

# ====================================================
# TAB 3 — IMPORTANT FACTORS
# ====================================================
with tab3:
    st.header("📊 Top Factors Affecting Revenue")

    try:
        model_inner = model.named_steps["model"]
        pre = model.named_steps["preprocessor"]

        if hasattr(model_inner, "feature_importances_"):
            num_features = pre.transformers_[0][2]
            cat_features = pre.transformers_[1][2]
            cat_onehot = pre.named_transformers_["cat"].named_steps["onehot"].get_feature_names_out(cat_features)

            feature_names = list(num_features) + list(cat_onehot)

            fi = pd.DataFrame({
                "Feature": feature_names,
                "Importance": model_inner.feature_importances_
            }).sort_values("Importance", ascending=False).head(10)

            fig = px.bar(fi, x="Importance", y="Feature",
                         orientation="h",
                         title="Most Influential Features")
            st.plotly_chart(fig, use_container_width=True)

        else:
            st.info("ℹ️ Model does not support feature importance.")

    except Exception as e:
        st.error("⚠ Could not load feature importance.")
        st.code(str(e))

# ====================================================
# TAB 4 — DYNAMIC REVENUE INSIGHTS
# ====================================================
with tab4:
    st.header("📈 Personalized Revenue Insights")

    if len(st.session_state.history) == 0:
        st.warning("Predict at least one result to view insights.")
    else:
        latest = pd.DataFrame([st.session_state.history[-1]])

        st.subheader("🎯 Latest Prediction Summary")
        st.write(latest)

        views_val = latest["views"].iloc[0]
        likes_val = latest["likes"].iloc[0]
        comments_val = latest["comments"].iloc[0]
        watch_val = latest["watch_time_minutes"].iloc[0]
        length_val = latest["video_length_minutes"].iloc[0]
        subs_val = latest["subscribers"].iloc[0]
        revenue_val = latest["revenue"].iloc[0]

        engagement = (likes_val + comments_val) / max(views_val, 1)
        avg_watch = watch_val / max(views_val, 1)
        retention = watch_val / max(length_val, 1)

        st.subheader("🧠 Smart Insights Based on Your Prediction")

        insights = []

        # revenue level
        if revenue_val < 100:
            insights.append("💸 **Low predicted revenue** — Improve watch time and engagement.")
        elif revenue_val < 250:
            insights.append("💡 **Moderate revenue** — Small improvements in retention will help.")
        else:
            insights.append("🔥 **High revenue potential!** Strong performance indicators detected.")

        # watch-time insights
        if avg_watch < 1:
            insights.append("⏱ **Very low average watch time** — viewers drop early.")
        elif avg_watch < 3:
            insights.append("🎬 **Decent average watch time** — increase content depth.")
        else:
            insights.append("🚀 **Excellent average watch time!** YouTube rewards this heavily.")

        # retention
        if retention < 2:
            insights.append("📉 **Weak retention** — improve opening hook & pacing.")
        elif retention < 5:
            insights.append("📈 **Good retention** — could be strengthened further.")
        else:
            insights.append("🏆 **Excellent retention!** Strongly boosts monetization.")

        # engagement
        if engagement < 0.02:
            insights.append("💬 **Low engagement rate (<2%)** — encourage viewers to like/comment.")
        elif engagement < 0.05:
            insights.append("👍 **Moderate engagement** — add calls-to-action.")
        else:
            insights.append("🔥 **Very high engagement!** Helps boost algorithm reach.")

        # subscribers vs views
        if subs_val > views_val:
            insights.append("👥 **Subscribers > Views** — Improve thumbnails/CTR.")
        elif views_val > 5 * subs_val:
            insights.append("📢 **High viral reach** — video is performing beyond your subscriber base.")
        else:
            insights.append("👀 **Balanced reach** — consistent with audience size.")

        st.write("---")
        for item in insights:
            st.markdown(f"✔ {item}")
