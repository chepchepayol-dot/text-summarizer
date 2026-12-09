import os 
import streamlit as st
from google import genai

try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def summarize(text, style, length): 
    prompt = (
        f"Summarize the text below. \n"
        f"Style: {style}\n"
        f"Length: {length}\n\n"
        f"Text:\n{text}"
    )
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt,
    )
    return response.text

st.title("Caca Text Summarizer")

text = st.text_area("Paste your text here", height=250)
style = st.selectbox("Style", ["Simple", "Formal", "Explain to a child"])
length = st.selectbox("Length", ["Two sentences", "5 bullet points", "Three paragraphs"])

if st.button("Summarize"):
    if not text.strip():
        st.warning("Please paste some text first.")
    else:
        with st.spinner("Summarizing..."):
            try:
                summary = summarize(text, style, length)
                st.write(summary)
            except Exception as e:
                st.error(f"Something went wrong: {e}")
