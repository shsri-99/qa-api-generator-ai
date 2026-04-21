import streamlit as st
from logic import scrape_url, generate_api_code
from dotenv import load_dotenv
import os
import streamlit.components.v1 as components

# --- SETUP ---
load_dotenv()
saved_key = os.getenv("GEMINI_API_KEY")

st.set_page_config(page_title="APISynapse", page_icon="⚡", layout="wide")

# Browser Safety script
components.html("<script>window.onbeforeunload = function() { return 'Save your code?'; };</script>", height=0)

# --- SESSION STATE ---
# We initialize inputs here so they don't vanish when the app reruns
if "my_output" not in st.session_state:
    st.session_state.update({
        "my_output": "",
        "base_url": "",
        "active_mode": "",
        "manual_text": "",
        "doc_url": ""
    })

def reset_app():
    for key in ["my_output", "doc_url", "manual_text", "base_url", "active_mode"]:
        st.session_state[key] = ""

# --- SIDEBAR ---
st.sidebar.header("⚙️ Settings")
api_key = saved_key if saved_key else st.sidebar.text_input("Gemini API Key:", type="password")

selected_mode = st.sidebar.selectbox("Output Format", ["Playwright (Automation)", "cURL (Postman/Bruno)"])
st.sidebar.text_input("API Base URL", key="base_url")

st.sidebar.divider()
st.sidebar.button("🗑️ Reset Everything", on_click=reset_app)

# --- MAIN UI ---
st.title("⚡ APISynapse")
st.markdown("Professional API Code Generator.")

st.subheader("📖 Step 1: Provide Documentation")

# STEP 1: KEPT EXACTLY AS YOU REQUESTED
manual_input = st.text_area(
    "1. 🚀 Step 1: Give me the Data (just copy paste the swagger link)",
    height=250,
    key="manual_text"
)

st.markdown("--- **OR** ---")

# STEP 2: MOST SUITABLE LABEL
url_input = st.text_input(
    "🚀 Step 2: Direct Link to Raw API Data (JSON URL)",
    key="doc_url",
    placeholder="Example: https://reqres.in/api/users"
)

# --- ACTION ---
if st.button("🚀 Generate"):
    if not api_key:
        st.error("🔑 Please provide an API Key in the sidebar.")
    elif not st.session_state["manual_text"] and not st.session_state["doc_url"]:
        st.warning("⚠️ Please provide data in Step 1 or a link in Step 2.")
    else:
        try:
            # Determine which data to use
            if st.session_state["doc_url"] and not st.session_state["manual_text"]:
                with st.spinner("🔍 Fetching data..."):
                    doc_data = scrape_url(st.session_state["doc_url"])
            else:
                doc_data = st.session_state["manual_text"]

            with st.spinner("🧠 AI is building your code..."):
                output = generate_api_code(api_key, selected_mode, st.session_state["base_url"], doc_data)
                st.session_state["my_output"] = output
                st.session_state["active_mode"] = selected_mode

        except Exception as e:
            st.error(f"🚨 Error: {str(e)}")
            if "read website" in str(e).lower() or "401" in str(e):
                st.info("💡 Pro-Tip: The site blocked the auto-read. Try copying the text manually into Step 1.")

# --- DISPLAY ---
if st.session_state["my_output"]:
    st.divider()
    st.subheader(f"✅ Generated {st.session_state['active_mode']}")
    lang = "bash" if "cURL" in st.session_state["active_mode"] else "typescript"
    st.code(st.session_state["my_output"], language=lang)