# 🤖 Digital Twin Agent

An AI-powered Digital Twin built using Large Language Models (LLMs) and Agentic AI patterns. This agent can answer questions as if it were me, using tools and memory.

## ✨ Features

- 💬 Conversational AI powered by Groq (LLaMA 3.1)
- 🛠️ Tool use — real-world actions like push notifications
- 🧠 Persistent memory via summary context
- 🖥️ Clean chat UI built with Gradio
- 🔁 Agentic loop — agent decides when to use tools

## 🧱 Tech Stack

- Python 3.12
- Groq API (LLaMA 3.1 8b)
- OpenAI-compatible API format
- Gradio (Chat UI)
- Pushover (Push notifications)
- dotenv (API key management)

## 🚀 How to Run

1. Clone the repo
```bash
   git clone https://github.com/Aasthaahuja/digital-twin-agent.git
   cd digital-twin-agent
```

2. Install dependencies
```bash
   pip install -r requirements.txt
```

3. Create a `.env` file
OPENAI_API_KEY=your_groq_api_key_here
PUSHOVER_USER=your_pushover_user_key
PUSHOVER_TOKEN=your_pushover_app_token

4. Run the app
```bash
   python app.py
```

## 🤖 Agentic Patterns Used

- **Tool Use** — Agent decides when to call external tools
- **Agentic Loop** — Continuous reasoning until task is complete
- **Memory via Context** — Personal summary injected as system prompt

## 📚 Course

Built as part of the **AI Engineer Agentic Track: The Complete Agent & MCP Course** on Udemy.
