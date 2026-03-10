# 🤖 AI Agent Chatbot

This project is a simple **AI Agent built using LangChain and OpenAI**.
The agent can reason using an LLM and decide when to use tools such as a calculator.

A simple **web interface built with Streamlit** allows users to interact with the agent in a browser.

---

## 🚀 Features

* 🤖 LLM-powered reasoning
* 🧠 Agent decision making
* 🧮 Calculator tool for math problems
* 🌐 Web interface using Streamlit
* ⚡ Built with LangChain + OpenAI

---

## 🛠 Tech Stack

* Python
* LangChain
* OpenAI API
* Streamlit

---

## 📂 Project Structure

```
ai-agent-chatbot
│
├── agent.py          # AI agent logic
├── ui.py             # Streamlit web interface
├── requirements.txt  # Python dependencies
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```
git clone https://github.com/YOUR_USERNAME/ai-agent-chatbot.git
cd ai-agent-chatbot
```

Create virtual environment:

```
python -m venv venv
```

Activate environment (Windows):

```
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## 🔑 Setup Environment Variables

Create a `.env` file and add your OpenAI API key:

```
OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

Start the Streamlit app:

```
streamlit run ui.py
```

Open in browser:

```
http://localhost:8501
```

---

## 🧪 Example

Input:

```
45 * 23
```

Output:

```
1035
```

---

## 🎯 Future Improvements

* Chat history
* More AI tools (web search, weather API)
* Memory-enabled agents
* Multi-agent systems

---

## 📚 Learning Goals

This project demonstrates core **Agentic AI concepts**:

* LLM reasoning
* Tool usage
* Agent decision making
* Simple AI interface

---

## 👨‍💻 Author

Built while learning **Agentic AI and LLM application development**.
