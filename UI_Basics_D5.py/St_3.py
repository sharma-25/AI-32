import streamlit as St
import time
St.set_page_config(page_title="Chatbot App Demo")
St.title("Chatbot UI Demo")

'''with St.chat_message("user"):
    St.write("Hello from the user side!")'''

with St.chat_message("assistant"):
    St.write("Hello , I am your assistant. Type something to get started")

user_message=St.chat_input("Type something...")
if user_message:
    with St.chat_message("user"):
        St.write(user_message)
    with St.chat_message("assistant"):
        with St.spinner("Thinking..."):
            time.sleep(1.5)
        St.write(f"Hey,you wrote: (user_message),but I'm still in development.I can't reply.")

             

