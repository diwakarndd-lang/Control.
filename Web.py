import streamlit as st
import time

# --- 1. CONFIGURATION ---
st.set_page_config(page_title="MONARCH SYSTEM", page_icon="🧿", layout="centered")

# Initialize session states (The system memory)
if 'aura' not in st.session_state:
    st.session_state.aura = 45
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False

# --- 2. AUTHENTICATION GATE ---
if not st.session_state.authenticated:
    st.title("🔒 SYSTEM ENCRYPTION")
    password = st.text_input("ENTER ACCESS KEY:", type="password")
    if st.button("UNLOCK"):
        if password == "Ryu13": # You can change this password
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("ACCESS DENIED: INSUFFICIENT RANK")
    st.stop()

# --- 3. MAIN INTERFACE (Once Logged In) ---
st.title("🧿 MONARCH DASHBOARD")
st.sidebar.header(f"RANK: OBSERVER")

# Aura Progress
st.write(f"### AURA SYNC: {st.session_state.aura}%")
st.progress(st.session_state.aura / 100)

# The Scanner Logic
st.subheader("🕵️ TARGET SCANNER")
col1, col2 = st.columns(2)
with col1:
    ego = st.selectbox("Ego Level:", ["Low", "High"])
with col2:
    intel = st.selectbox("Intelligence Type:", ["Emotion", "Logic"])

if st.button("EXECUTE SCAN"):
    with st.spinner("Analyzing Spirit Core..."):
        time.sleep(1)
        if ego == "High" and intel == "Emotion":
            st.warning("RESULT: [FRAUD] - Strategy: Ignore outbursts.")
        elif ego == "High" and intel == "Logic":
            st.info("RESULT: [RIVAL ACE] - Strategy: Mirroring.")
        else:
            st.success("RESULT: [NEUTRAL] - No threat detected.")
        
        # Level up the aura
        st.session_state.aura = min(st.session_state.aura + 5, 100)
        st.rerun()