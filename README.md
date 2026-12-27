# 🤖 Digital Twin Agent

An AI-powered personal digital twin that represents my professional profile through an interactive conversational assistant. It uses personalized context, an LLM, and custom tools to answer questions about my background, skills, projects, and career journey.

## ✨ Features

- **Interactive AI Chat:** Conversational interface built with Gradio.
- **Personalized Context:** Uses professional profile information and custom system instructions to generate relevant responses.
- **LLM Integration:** Powered by Groq API using the `openai/gpt-oss-120b` model.
- **Agentic Tool Calling:** Supports custom function calling and tool execution through a dedicated tool-handling workflow.
- **Persistent Context:** Uses profile summaries to maintain relevant personal context.
- **Push Notifications:** Integrates with Pushover for notifications through custom tools.
- **Custom UI:** Includes tailored CSS, JavaScript, and example prompts for an improved chat experience.

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Language | Python |
| Interface | Gradio |
| LLM | OpenAI GPT-OSS 120B via Groq |
| API Integration | OpenAI-compatible API |
| Agent Workflow | Function / Tool Calling |
| Notifications | Pushover API |
| Styling | CSS, JavaScript |

## 🏗️ Project Structure

```text
digital-twin-agent/
│
├── app.py              # Main application and agent loop
├── context.py          # Personal context and system prompt
├── tools.py            # Custom tools and tool-call handling
├── styles.py           # UI styling and custom components
├── summary.txt         # Personalized profile summary
├── linkedin.pdf        # Professional profile information
├── requirements.txt    # Python dependencies
├── .gitignore
└── README.md
```

## ⚙️ How It Works

1. **Context Loading:** The application loads personalized information and constructs a system prompt.
2. **User Interaction:** Users interact with the digital twin through the Gradio chat interface.
3. **LLM Processing:** The Groq-hosted language model processes the query using the provided context.
4. **Tool Selection:** When required, the model generates structured tool calls.
5. **Tool Execution:** Custom functions execute the requested operations, and their results are returned to the model.
6. **Response Generation:** The agent generates a conversational response using the available context and tool results.

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Aasthaahuja/digital-twin-agent.git
cd digital-twin-agent
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**macOS / Linux**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key

PUSHOVER_USER=your_pushover_user_key
PUSHOVER_TOKEN=your_pushover_app_token
```

- Get your Groq API key from [Groq Console](https://console.groq.com/keys).
- Pushover credentials are needed for notification functionality.

Never commit your API keys or `.env` file to GitHub.

### 5. Run the Application

```bash
python app.py
```

Open the local Gradio application:

```text
http://127.0.0.1:7860
```

## 🔐 Security

- API credentials are managed through environment variables.
- Sensitive configuration files should be excluded using `.gitignore`.
- Personal profile documents should be reviewed before making the repository public.

## 🎯 Learning Outcomes

Through this project, I explored:

- Building LLM-powered conversational applications.
- Designing system prompts with personalized context.
- Implementing function calling and custom tool execution.
- Managing multi-step agent interaction loops.
- Integrating external APIs into AI applications.
- Building and deploying interactive Python applications.

## 👩‍💻 Author

**Aastha Ahuja**

- GitHub: [@Aasthaahuja](https://github.com/Aasthaahuja)
- Project: [Digital Twin Agent](https://github.com/Aasthaahuja/digital-twin-agent)

---

*Built as a hands-on exploration of AI agents, LLM integration, and personalized conversational systems.*
