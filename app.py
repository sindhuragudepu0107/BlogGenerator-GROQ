import streamlit as st
from code_review import review_code

st.set_page_config(
    page_title="AI Code Reviewer",
    page_icon="💻"
)

st.title("💻 AI Code Reviewer using Groq API")

code = st.text_area("Paste your code here", height=400)

if st.button("Review Code"):
    if not code.strip():
        st.warning("Please paste some code.")
    else:
        with st.spinner("Reviewing..."):
            result = review_code(code)

        st.markdown(result)