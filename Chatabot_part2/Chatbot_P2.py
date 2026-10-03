'''from ollama import chat
import streamlit as St

St.set_page_config(page_title = "LlamaBot App",page_icon="🤖")
St.title("LlamaBot - Here to talk!")

personality = "you are a friend and paitent tutor named Llama. Answer warmly. Keep the answer within one sentence."


if "history" not in St.session_state:
    St.session_state.history = [{"role" : "system" ,"content" : personality}]

with St.sidebar:
    St.header("chat controls")
    St.button("clear chat")
    St.button("change personality")

with St.chat_message("assistant"):
    St.write("Hello! Im Llama. ask something to get started.")

for msg in St.session_state.history[1:]:
    with St.chat_message(msg["role"]):
        St.write(msg["content"])

question = St.chat_input("Type something...")
if question:
    St.session_state.history.append({"role":"user","content":question})

    with St.chat_message("user"):
        St.write(question)

    try:
        with St.spinner("Thinking..."):
            response=chat(model="llama3.2",messages=St.session_state.history)
        reply=response["message"]["content"]
        St.session_state.history.append({"role":"assistant","content":reply})

        with St.chat_message("assistant"):
            St.write(reply)
    except Exception as e:
        St.write("ollama is not working. try again.")'''




from ollama import chat
import streamlit as St

St.set_page_config(page_title = "LlamaBot App",page_icon="🤖")
St.title("LlamaBot - Here to talk!")

personality = "you are a friend and paitent tutor named Llama. Answer warmly. Keep the answer within one sentence."
personality_2="you are a good tutor. Giving answer too quick."

if "history" not in St.session_state:
    St.session_state.history = [{"role" : "system" ,"content" : personality}]

if "toast_msg" not in St.session_state:
    St.session_state.toast_msg=None

if St.session_state.toast_msg:
    St.toast(St.session_state.toast_msg[0], St.session_state.toast_msg[1])
    St.session_state.toast_msg=None

with St.sidebar:
    St.header("chat controls")
    if St.button("clear chat", type="primary"):
        St.session_state.history=[{"role":"system","content":personality}]
        St.session_state.toast_msg=("chat cleared successfully!","🗳️")
        St.rerun()
    if St.button("change personality"):
        St.session_state.history[0]["content"]=personality_2
        St.session_state.toast_msg=("Bot personality changed successfully!","🗳️")
        St.rerun()

with St.chat_message("assistant"):
    St.write("Hello! Im Llama. ask something to get started.")

for msg in St.session_state.history[1:]:
    with St.chat_message(msg["role"]):
        St.write(msg["content"])

question = St.chat_input("Type something...")
if question:
    St.session_state.history.append({"role":"user","content":question})

    with St.chat_message("user"):
        St.write(question)

    try:
        with St.spinner("Thinking..."):
            response=chat(model="llama3.2",messages=St.session_state.history)
        reply=response["message"]["content"]
        St.session_state.history.append({"role":"assistant","content":reply})

        with St.chat_message("assistant"):
            St.write(reply)
    except Exception as e:
        St.write("ollama is not working. try again.")
    
