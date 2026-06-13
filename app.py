import streamlit as st
import requests

st.title("🧠 Healthcare AI Copilot")

# ✅ API endpoint (make sure this matches your port)
API_URL = "https://healthcare-api.onrender.com/ask"

# Store chat history
if "history" not in st.session_state:
    st.session_state.history = []

# User input
query = st.text_input("Ask about patient risk")

if query:
    try:
        response = requests.post(API_URL, json={"query": query})

        if response.status_code == 200:
            data = response.json()

            answer = f"""
📊 Prediction: {data['risk']}

🔍 Factors:
- {'\n- '.join(data['factors'])}
"""
        else:
            answer = "❌ Error: API not responding"

    except Exception as e:
        answer = f"❌ Connection error: {str(e)}"

    # Save history
    st.session_state.history.append(("You", query))
    st.session_state.history.append(("AI", answer))

# Display chat
for role, text in st.session_state.history:
    if role == "You":
        st.markdown(f"**🧑 {text}**")
    else:
        st.markdown(f"**🤖 {text}**")