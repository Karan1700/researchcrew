import streamlit as st

class StreamlitLogger:
    def __init__(self):
        self.container = st.empty()

    def write(self, message):
        self.container.markdown(message)

    def flush(self):
        pass
