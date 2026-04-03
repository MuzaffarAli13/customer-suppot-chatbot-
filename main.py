import streamlit as st
from agents import Agent, Runner, OpenAIChatCompletionsModel, set_tracing_disabled
from dotenv import load_dotenv
import os
from openai import AsyncOpenAI
# from whatsapp_sender import send_whatsapp_message
import asyncio
from post_data import post_all_complaints_from_sheet
from instructions import service_agent_instructions

load_dotenv()
set_tracing_disabled(True)

API_KEY = os.getenv("GEMINI_API_KEY")

external_client = AsyncOpenAI(
    api_key=API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)

InnovistaCare = Agent(
    name="AI Service Sales Agent",
    instructions=service_agent_instructions,
    model=model,
    tools=[post_all_complaints_from_sheet],
)






# Streamlit App
st.title("AI Service Sales Agent")

st.markdown("""
###
Your smart digital assistant that listens, understands, and delegates your concerns to the right team — instantly and intelligently. Automated support, 24/7.
###
""")

prompt = st.text_area("📝Enter Details:")

if "history" not in st.session_state:
    st.session_state.history = []


if st.button("📨 Submit"):
    with st.spinner("please wait..."):
        st.session_state.history.append({"role": "user", "content": prompt})

        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)

        result = loop.run_until_complete(
            Runner.run(
                starting_agent=InnovistaCare,
                input=st.session_state.history
            )
        )

        prompt = ""
        st.session_state.history.append({"role": "assistant", "content": result.final_output})

        st.success("Reply from Assistant:")
        st.write(result.final_output)
