
from openai import OpenAI
from context import TWIN_SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from styles import CSS, JS, EXAMPLES
from dotenv import load_dotenv
from pathlib import Path
import gradio as gr
import os

# -----------------------------
# Load Environment Variables
# -----------------------------
'''
dotenv_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path, override=True)
'''

load_dotenv(Path(__file__).resolve().parent / ".env")
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")
MODEL_NAME = "openai/gpt-oss-120b"

openai = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

system = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]


# -----------------------------
# Clean Gradio History
# -----------------------------
def clean_history(history):
    cleaned = []

    for item in history:

        if isinstance(item, dict):
            cleaned.append({
                "role": item["role"],
                "content": item["content"]
            })

        elif isinstance(item, (list, tuple)) and len(item) == 2:
            user, assistant = item

            if user:
                cleaned.append({"role": "user", "content": user})

            if assistant:
                cleaned.append({"role": "assistant", "content": assistant})

    return cleaned


# -----------------------------
# Chat Function
# -----------------------------
def chat(message, history):

    history = clean_history(history)

    messages = (
        system
        + history
        + [{"role": "user", "content": message}]
    )

    response = openai.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        tools=tools,
    )

    while response.choices[0].finish_reason == "tool_calls":

        assistant_message = response.choices[0].message

        tool_calls = assistant_message.tool_calls

        tool_results = handle_tool_calls(tool_calls)

        messages.append(assistant_message)
        messages.extend(tool_results)

        response = openai.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            tools=tools,
        )

    return response.choices[0].message.content


# -----------------------------
# Launch
# -----------------------------
if __name__ == "__main__":

    demo = gr.ChatInterface(
        fn=chat,
        examples=EXAMPLES,
        cache_examples=False,
        title="Digital Twin",
        description="Talk to my AI twin about my career.",
        chatbot=gr.Chatbot(
            show_label=False,
            type="messages"
        ),
        type="messages",
        css=CSS,
        js=JS,
        theme=gr.themes.Base(),
    )

    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 10000))
    )