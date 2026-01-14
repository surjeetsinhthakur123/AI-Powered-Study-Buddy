import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI

# -------------------- LOAD ENV --------------------
load_dotenv()

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="AI-Powered Study Buddy",
    layout="centered"
)

st.title("📚 AI-Powered Study Buddy")
st.caption("Explain • Summarize • Quiz • Flashcards")

# -------------------- LOAD PERPLEXITY API KEY --------------------
PERPLEXITY_API_KEY = os.getenv("PERPLEXITY_API_KEY")

if not PERPLEXITY_API_KEY:
    st.error("❌ PERPLEXITY_API_KEY not found in environment variables.")
    st.stop()

# ✅ Perplexity uses OpenAI-compatible API with custom base_url
client = OpenAI(
    api_key=PERPLEXITY_API_KEY,
    base_url="https://api.perplexity.ai"
)

# -------------------- AI FUNCTION --------------------
def ai_response(prompt: str) -> str:
    response = client.chat.completions.create(
        model="sonar-pro",   # ✅ CORRECT MODEL
        messages=[
            {"role": "system", "content": "You are a helpful AI study assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.6,
        max_tokens=600
    )
    return response.choices[0].message.content

# -------------------- USER INPUT --------------------
topic = st.text_area(
    "✏️ Enter your topic / notes",
    height=150,
    placeholder="Example: Explain Machine Learning in simple terms"
)

task = st.selectbox(
    "🎯 Choose an action",
    (
        "Explain the Topic Simply",
        "Summarize the Notes",
        "Generate Quiz Questions",
        "Create Flashcards"
    )
)

# -------------------- BUTTON --------------------
if st.button("🚀 Generate"):

    if not topic.strip():
        st.warning("⚠️ Please enter a topic or notes.")
    else:
        with st.spinner("🤖 Thinking with Perplexity..."):

            prompts = {
                "Explain the Topic Simply":
                    f"Explain the following topic in very simple language for a student:\n\n{topic}",

                "Summarize the Notes":
                    f"Summarize the following notes into short, clear bullet points:\n\n{topic}",

                "Generate Quiz Questions":
                    f"Create 5 quiz questions with answers based on the following topic:\n\n{topic}",

                "Create Flashcards":
                    f"Create 5 flashcards in Question : Answer format from the following topic:\n\n{topic}"
            }

            result = ai_response(prompts[task])

        st.success("✅ Generated Successfully!")
        st.markdown("### 📌 Output")
        st.write(result)

# -------------------- FOOTER --------------------
st.markdown("---")
st.caption("AI-Powered Study Buddy | Streamlit")
