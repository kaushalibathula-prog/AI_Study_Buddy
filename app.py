import streamlit as st

# 🌟 Set high-end page layout config first
st.set_page_config(
    page_title="AI Powered Study Buddy",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 🎨 Custom CSS Injection for Premium Styling
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .hero-box {
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
        padding: 2.5rem;
        border-radius: 12px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
    }
    .metric-card {
        background-color: #1f2937;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #3b82f6;
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)  # 💎 FIXED HERE

# 🚀 Hero Banner Section
st.markdown("""
    <div class="hero-box">
        <h1 style='margin: 0; font-size: 2.5rem; color: white;'>🎓 AI-Powered Study Buddy</h1>
        <p style='font-size: 1.1rem; opacity: 0.9; color: white; margin-top: 0.5rem;'>Your intelligent offline edge-computing environment for high-yield learning.</p>
    </div>
""", unsafe_allow_html=True)  # 💎 FIXED HERE

# Layout Splitting into Columns
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 🛠️ Platform Core Capability Spectrum")
    
    st.markdown("""
    <div class="metric-card">
        <h4 style='color: #3b82f6; margin-top: 0;'>📝 Localized Notes Summarizer</h4>
        <p style='color: #e5e7eb;'>Upload large lecture PDFs to automatically run a localized frequency matrix token parsing algorithm. Distill core engineering principles into readable text summary checklists completely offline.</p>
    </div>
    <div class="metric-card">
        <h4 style='color: #3b82f6; margin-top: 0;'>🧠 Active Recall Quiz Generator</h4>
        <p style='color: #e5e7eb;'>Uses an ephemeral memory ChromaDB vector mapping database engine to test yourself via strict markdown multiple-choice query grids based directly on your study materials.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("### 🔐 Security Gateway")
    
    # Dynamic display based on authentication status
    is_logged_in = st.session_state.get("logged_in", False)
    
    if is_logged_in:
        st.success(f"⚡ Authorized Session active as: **{st.session_state.get('username', 'User')}**")
        st.info("👈 Use the left sidebar index to access your unlocked evaluation tools.")
    else:
        st.warning("🔒 Access State: Locked")
        st.write("Please sign in through the primary authentication portal to authorize your local vector environment.")
        
        # Big, beautiful action navigation helper button
        st.info("💡 **Action Required:** Expand the left sidebar panel menu and select your login portal to begin.")