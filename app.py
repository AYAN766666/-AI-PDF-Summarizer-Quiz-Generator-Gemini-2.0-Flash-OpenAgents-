
import streamlit as st
import asyncio
import threading
import functools
import io
import os
import PyPDF2
from dotenv import load_dotenv

# --- Load GEMINI API key from .env ---
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    st.error("GEMINI_API_KEY not set in .env file.")
    st.stop()

# --- OpenAgents + Gemini Imports ---
from agents import Agent, AsyncOpenAI, OpenAIChatCompletionsModel, Runner, RunConfig
from openai.types.responses import ResponseTextDeltaEvent

# ---------------------------- ASYNC LOOP SETUP ----------------------------
loop = asyncio.new_event_loop()

def start_loop(loop):
    asyncio.set_event_loop(loop)
    loop.run_forever()

t = threading.Thread(target=start_loop, args=(loop,), daemon=True)
t.start()

def run_async(coro):
    return asyncio.run_coroutine_threadsafe(coro, loop).result()

# ---------------------------- PDF PROCESSING ----------------------------
def extract_pdf_text(pdf_bytes: bytes) -> str:
    try:
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_bytes))
        text = ""
        for page in pdf_reader.pages:
            part = page.extract_text()
            if part:
                text += part + "\n"
        return text
    except Exception as e:
        return ""

# ---------------------------- AGENT DEFINITION ----------------------------
class PDFOpenAgentsAgent:
    def __init__(self):
        self.client = AsyncOpenAI(
            api_key=GEMINI_API_KEY,
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
        )

        self.model = OpenAIChatCompletionsModel(
            model="gemini-2.0-flash",
            openai_client=self.client
        )

        self.run_config = RunConfig(
            model=self.model,
            model_provider=self.client,
            tracing_disabled=True
        )

        self.agent = Agent(
            name="PDF Agent",
            instructions="You summarize and generate quizzes from text.",
            model=self.model
        )

    async def _run_agent(self, prompt):
        result = Runner.run_streamed(
            starting_agent=self.agent,
            input=prompt,
            run_config=self.run_config
        )
        final_text = ""
        async for event in result.stream_events():
            if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
                final_text += event.data.delta
        return final_text

    async def generate_summary(self, text):
        prompt = f"""
        Summarize the following PDF text.
        Provide a clean, structured and easy-to-read summary.

        TEXT:
        {text}
        """
        return await self._run_agent(prompt)

    async def generate_quiz(self, text):
        prompt = f"""
        Create a quiz of 5 MCQs from the following text.
        Each question must have 4 options and one correct answer.

        TEXT:
        {text}
        """
        return await self._run_agent(prompt)

# ---------------------------- STREAMLIT UI ----------------------------
st.set_page_config(page_title="AI PDF Agent", layout="wide")
st.title("📄 AI PDF Summarizer + Quiz Generator (Gemini 2.0 Flash + OpenAgents)")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    pdf_bytes = uploaded_file.read()
    text = extract_pdf_text(pdf_bytes)

    if text.strip() == "":
        st.error("No text found in PDF.")
    else:
        st.success("✅ PDF text extracted!")

        agent = PDFOpenAgentsAgent()

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📝 Summary")
            if st.button("Generate Summary"):
                with st.spinner("Generating summary..."):
                    summary = run_async(agent.generate_summary(text))
                    st.write(summary)

        with col2:
            st.subheader("🧠 Quiz Generator")
            if st.button("Generate Quiz"):
                with st.spinner("Generating quiz..."):
                    quiz = run_async(agent.generate_quiz(text))
                    st.write(quiz)
else:
    st.info("Please upload a PDF file to begin.")

# ---------------------------- SIDEBAR ----------------------------
st.sidebar.header("About")
st.sidebar.markdown("""
This application demonstrates a complete AI agent built using:
- **Streamlit** for the UI
- **PyPDF2** for PDF text extraction
- **Google Gemini API** (`gemini-2.0-flash`) for AI capabilities
- An agent-based architecture inspired by **OpenAgents SDK**

The agent reads an uploaded PDF, summarizes it, and can generate a quiz from its content.
""")
