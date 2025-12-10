import streamlit as st
import google.generativeai as genai

if "chat_data" not in st.session_state:
    st.session_state.chat_data =[]

API_KEY = "AIzaSyAGZTjy8PnJYn166TTNFovAQ1h7jBrxzR8"

genai.configure(api_key= API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

st.title ("DADA 🤖 BOT")

st.subheader("What you want")

user_input= st.chat_input("ASK....!")

if user_input:

    st.session_state.chat_data.append(("user",user_input))

    if "who build you" in user_input or "who make you" in user_input or "who devloped you" in user_input:
        responce = "I am an AI model. Desined and developed by ABHAY (*DADA*)"

        st.session_state.chat_data.append(("assistant", responce))
        
    else:
        responce = model.generate_content(user_input)
        
        st.session_state.chat_data.append(("assistant", responce.text))
   
for key, data in st.session_state.chat_data:
    with st.chat_message(key):
        if key == "user":
            st.warning(data)
        else:
            st.success(data)