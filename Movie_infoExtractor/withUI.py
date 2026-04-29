import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate

# ------------------- PAGE CONFIG -------------------
st.set_page_config(
    page_title="Info Extractor AI",
    page_icon="🧠",
    layout="centered"
)

# ------------------- STYLING -------------------
st.markdown("""
<style>
.main {
    background-color: #0e1117;
}

.stTextArea textarea {
    border-radius: 12px;
}

.result-box {
    background-color: #1e1e2f;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #333;
    margin-top: 10px;
}
</style>
""", unsafe_allow_html=True)

# ------------------- TITLE -------------------
st.title("🧠 Smart Information Extractor")
st.caption("Paste any paragraph and extract structured insights instantly")

# ------------------- LOAD MODEL -------------------
load_dotenv()

model = init_chat_model(
    model="llama-3.3-70b-versatile",
    model_provider="groq",
    temperature=0
)

prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an intelligent information extraction assistant.

Extract useful and relevant information from the given text.
Follow rules:
- No hallucination
- Be concise
- Use bullet points"""),

    ("human", """Extract information from this paragraph:

{paragraph}""")
])

# ------------------- INPUT -------------------
user_input = st.text_area(
    "📄 Enter your paragraph:",
    height=200,
    placeholder="Paste your text here..."
)

# ------------------- BUTTON -------------------
if st.button("🚀 Extract Information"):

    if user_input.strip() == "":
        st.warning("⚠️ Please enter some text first.")
    else:
        with st.spinner("Analyzing..."):

            # ---- YOUR ORIGINAL CODE (UNCHANGED) ----
            final_prompt = prompt.invoke({
                "paragraph": user_input
            })

            response = model.invoke(final_prompt)

        # ------------------- OUTPUT -------------------
        st.markdown("### 📊 Extracted Insights")

        # 🔥 FIX: render markdown separately so bullets work
        st.markdown('<div class="result-box">', unsafe_allow_html=True)
        st.markdown(response.content)   # <-- THIS FIXES BULLETS
        st.markdown('</div>', unsafe_allow_html=True)

# ------------------- FOOTER -------------------
st.markdown("---")
st.caption("Built with LangChain + Groq + Streamlit")