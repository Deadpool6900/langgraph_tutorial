Streamlit does not primarily store st.session_state in the browser.

The state lives on the Streamlit server process (Python backend), keyed to a user session connected through WebSocket.