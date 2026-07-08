# 🧠 Customer Support Swarm - Multi-Agent AI System

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An advanced, production-ready multi-agent customer support system built with **LangGraph Swarm** pattern. This system implements specialized AI agents (Triage, Refund, and Technical Support) that dynamically hand off conversations to each other while maintaining full conversation history and state.

---

## 🚀 Features

- **Triage Agent**: Seamlessly classifies user requests and routes them to the correct specialist.
- **Refund Agent**: Specialized in handling billing, order inquiries, returns, and payment processes.
- **Technical Support Agent**: Diagnoses technical errors, debugs crashes, and troubleshoots client-side problems.
- **Dynamic Handoffs**: Allows agents to hand off the conversation dynamically with context preservation using handoff tools.
- **Memory Checkpointing**: Keeps track of conversation history and state across interactions using memory checkpointers.

---

## 🏗️ System Architecture

```mermaid
graph TD
    User([User Input]) --> Triage[Triage Agent]
    
    Triage -->|If refund/billing query| Refund[Refund Agent]
    Triage -->|If technical issue| Tech[Technical Support Agent]
    
    Refund -->|Hand back / Re-route| Triage
    Refund -->|Need tech help| Tech
    
    Tech -->|Hand back / Re-route| Triage
    Tech -->|Need refund help| Refund
```

---

## 🛠️ Tech Stack

- **Language**: Python 3.11+
- **Agent Framework**: [LangGraph](https://github.com/langchain-ai/langgraph) & Swarm pattern
- **LLM API**: OpenAI GPT-4o / ChatOpenAI
- **Environment**: Dotenv for secure credentials management

---

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/customer-support-swarm.git
   cd customer-support-swarm
   ```

2. **Set up a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install the package in editable mode:**
   ```bash
   pip install -e .
   ```

4. **Create a `.env` file:**
   Create a `.env` file in the root directory and add your API keys:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

---

## 🔧 Usage Example

Run the customized multi-agent customer support system using the provided custom agent launcher:

```bash
python run_customer_support.py
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

* **Original Library**: [langchain-ai/langgraph-swarm-py](https://github.com/langchain-ai/langgraph-swarm-py) (MIT License)
* **Modifications & Extensions**: Copyright (c) 2026 Ishu Singh. Added Triage, Refund, and Technical Support agents with custom tools and dynamic handoff logic.
