# import streamlit as st
# import requests
# import time

# st.set_page_config(layout="wide")

# st.markdown("""
# <style>
#     .block-container {
#         padding-top: 0rem;
#         padding-bottom: 0rem;
#         padding-left: 0rem;
#         padding-right: 0rem;
#         max-width: 100%;
#     }
#     [data-testid="stSidebar"] {
#         display: none;
#     }
# </style>
# """, unsafe_allow_html=True)

# API_URL = "http://localhost:8002"

# def type_writer(text, speed=0.02):
#     placeholder = st.empty()
#     typed = ""
#     for char in text:
#         typed += char
#         placeholder.markdown(typed)
#         time.sleep(speed)
#     return typed

# # Main Layout
# main_col1, main_col2 = st.columns([1, 2])

# with main_col1:
#     st.image("frontend/assets/Tiger-Mengukir-Keunggulan-Home-Banner-445x770.jpg", use_container_width=True)

# with main_col2:
#     # Header
#     col1, col2 = st.columns([1, 4], vertical_alignment="center")
#     with col1:
#         st.image("frontend/assets/maybank-logo.png", width=600)
#     with col2:
#         st.write("""
#         Rasakan pengalaman perbankan masa depan. Tanyakan apa saja pada asisten cerdas kami, 
#         temukan informasi yang tepat untuk Anda, dan dapatkan bantuan instan 24/7!
#         """)

#     if "history" not in st.session_state:
#         st.session_state.history = []
#         st.session_state.initial_greeting_rendered = False

#     if not st.session_state.initial_greeting_rendered:
#         with st.chat_message("assistant", avatar="frontend/assets/maybank-logo-small.jpg"):
#             typed = type_writer("Halo! Bagaimana saya bisa membantu Anda hari ini?")
        
#         st.session_state.history.append({
#             "role": "assistant",
#             "content": typed
#         })
        
#         st.session_state.initial_greeting_rendered = True

#     else:
#         for message in st.session_state.history:
#             role = message["role"]
#             content = message["content"]
            
#             if role == "assistant":
#                 with st.chat_message("assistant", avatar="frontend/assets/maybank-logo-small.jpg"):
#                     st.write(content)
#             else:
#                 with st.chat_message("user"):
#                     st.write(content)


#     def ask_backend(question: str):
#         resp = requests.post(f"{API_URL}/ask", json={"question": question})
#         resp.raise_for_status()
#         return resp.json()

#     question = st.chat_input("Type your question here…")

#     if question:
#         st.session_state.history.append({"role": "user", "content": question})
#         with st.chat_message("user"):
#             st.write(question)

#         try:
#             result = ask_backend(question)
#             answer = result["answer"]
#         except Exception as e:
#             answer = f"Error: {e}"

#         with st.chat_message("assistant", avatar="frontend/assets/maybank-logo-small.jpg"):
#             typed_answer = type_writer(answer)

#         st.session_state.history.append({
#             "role": "assistant",
#             "content": typed_answer
#         })
