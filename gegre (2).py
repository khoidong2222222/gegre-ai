import streamlit as st
import google.generativeai as genai

# Cấu hình API Key từ bảo mật của Streamlit
genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])

# Khởi tạo mô hình Gemini
model = genai.GenerativeModel('gemini-1.5-flash')

st.title("Gegre AI")
st.write("Xin chào! Mình là Gegre, trợ lý AI chuyên về Toán và Môi trường.")

# Khởi tạo lịch sử trò chuyện
if "messages" not in st.session_state:
    st.session_state.messages = []

# Hiển thị lịch sử trò chuyện
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Nhận câu hỏi từ người dùng
if prompt := st.chat_input("Tôi có thể giúp gì được cho bạn?"):
    # Hiển thị câu hỏi của bạn
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Gegre AI trả lời
    with st.chat_message("assistant"):
        try:
            response = model.generate_content(prompt)
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            st.error("Ôi, mình gặp lỗi nhỏ khi suy nghĩ. Bạn thử lại nhé!")
