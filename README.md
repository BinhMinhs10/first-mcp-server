# 🤖 MCP Server Demo — Build Your First MCP Server From Scratch

A hands-on demo project that shows how to build a **Model Context Protocol (MCP)** server and connect it to an LLM through a beautiful **Streamlit** chat interface, powered by **Groq**.

## ✨ Highlights

- 🔧 **MCP Server** built with [FastMCP](https://github.com/jlowin/fastmcp) — register tools with a simple decorator
- 💬 **Chat UI** powered by Streamlit with full conversation history
- ⚡ **Groq LLM** (Llama 3.3 70B) for fast, intelligent responses
- 🛠️ **5 built-in tools** the LLM can call on demand

## 🏗️ Architecture

```
User  ➜  Streamlit Chat UI  ➜  Groq LLM  ➜  MCP Server  ➜  Tools
                                   ⬆                          |
                                   └──────── result ──────────┘
```

**Key points:**
- The LLM never talks to tools directly.
- Tools live inside the MCP server.
- The MCP server executes tools on request and returns results to the LLM.

## 🛠️ Available Tools

| Tool | Description |
|---|---|
| `get_weather` | Get mock weather data for a city |
| `get_time` | Return the current time (with optional timezone) |
| `calculate` | Safely evaluate a math expression (e.g. `3 + 5 * 2`) |
| `calculate_operation` | Perform basic math: add, subtract, multiply, divide |
| `check_system_status` | Check the status of a named system (database, api, …) |

## 📦 Project Structure

```
first-mcp-server/
├── app.py            # Streamlit chat client — connects to MCP server & Groq
├── my_server.py      # MCP server — registers and exposes all tools
├── test_client.py    # Standalone test client to verify tools
├── main.py           # Default PyCharm entry point (unused)
├── requirement.txt   # Python dependencies
└── .env              # Environment variables (GROQ_API_KEY)
```

## 🚀 Getting Started


### Set up your Groq API key

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
```

> Get a free API key at [console.groq.com](https://console.groq.com).

### Run the app

```bash
streamlit run app.py
```

Open the URL shown in the terminal (usually `http://localhost:8501`) and start chatting!

### (Optional) Test tools directly

```bash
python test_client.py
```

## 🧩 How It Works

MCP is built on **three building blocks**:

| Concept | Role |
|---|---|
| **Server** | A Python script that exposes tools to an LLM. You run it, and it listens for requests. |
| **Tool** | A regular Python function decorated with `@mcp.tool`. It can do anything: fetch data, compute results, call APIs. |
| **Client** | Connects to the server and invokes tools. In this project the client is the Streamlit app; for testing, FastMCP provides a built-in client. |

**Chat flow:**
1. User sends a message via the Streamlit UI.
2. The message (with conversation history) is sent to **Groq**.
3. If the LLM decides a tool is needed, it returns a **tool call**.
4. The app forwards the call to the **MCP server**, which executes the tool.
5. The tool result is sent back to Groq for a **final answer**.
6. The answer is displayed in the chat.

## 📝 Dependencies

- [FastMCP](https://pypi.org/project/fastmcp/) — MCP server framework
- [Streamlit](https://streamlit.io/) — Chat UI
- [Groq](https://pypi.org/project/groq/) — LLM API client
- [python-dotenv](https://pypi.org/project/python-dotenv/) — `.env` file loader

## 📄 License

This project is open-source. Feel free to use, modify, and share.