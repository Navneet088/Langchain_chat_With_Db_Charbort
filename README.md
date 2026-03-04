# 🦜 LangChain: Chat With SQL Database

> **Query any SQL database in plain English — powered by Llama 3.1 via Groq**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-🦜-1C3C3C?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-Llama_3.1_8B-FF6B35?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)

---

## 📌 Overview

**LangChain Chat With SQL DB** is an end-to-end AI app that lets you **talk to your database in plain English**. No SQL knowledge required. Type a question like *"How many students scored above 80?"* and the agent writes, runs, and returns the answer — automatically.

Supports both a local **SQLite** database and any remote **MySQL** database, switchable from the sidebar with zero code changes.

---

## ✨ Features

| Feature | Description |
|--------|-------------|
| 🗄️ **Dual DB Support** | Toggle between local SQLite (`student.db`) and remote MySQL from the sidebar |
| 🔐 **Secure Credentials** | Password-masked fields for MySQL password and Groq API key |
| 🔒 **Read-Only SQLite** | SQLite opened in `mode=ro` — prevents any accidental writes to local DB |
| 🔑 **Password URL Encoding** | `quote_plus()` safely handles special characters (e.g. `@`, `#`) in MySQL passwords |
| 🧠 **SQL Agent** | `create_sql_agent` with `ZERO_SHOT_REACT_DESCRIPTION` — reasons before querying |
| 🛠️ **4 SQL Tools** | `sql_db_query`, `sql_db_schema`, `sql_db_list_tables`, `sql_db_query_checker` |
| 📋 **Custom ReAct Prompt** | Enforces strict Thought → Action → Observation → Final Answer format |
| 🔁 **10 Max Iterations** | Agent can retry up to 10 times to get a correct answer |
| 🛡️ **Parse Error Recovery** | `handle_parsing_errors=True` — agent self-corrects on malformed output |
| 📡 **Live Thought Streaming** | `StreamlitCallbackHandler` streams agent reasoning steps in real time |
| 💬 **Persistent Chat History** | Full conversation stored in `st.session_state` across turns |
| 🗑️ **Clear History Button** | One-click reset of the entire conversation from the sidebar |
| ⚡ **DB Connection Caching** | `@st.cache_resource(ttl="5h")` — reuses DB connection for 5 hours |

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **Streamlit** — chat UI and session management
- **LangChain** — SQL agent + toolkit orchestration
- **langchain-groq** — Groq-hosted Llama 3.1 8B Instant (streaming)
- **langchain-community** — `SQLDatabaseToolkit`, `StreamlitCallbackHandler`
- **SQLAlchemy** — database engine abstraction
- **sqlite3** — local SQLite connection (read-only mode)
- **mysql-connector-python** — MySQL connection driver
- **python-dotenv** — `.env` secret management

---

## 🚀 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/langchain-sql-chat.git
cd langchain-sql-chat
```

### 2. Install dependencies

```bash
pip install streamlit langchain langchain-groq langchain-community
pip install sqlalchemy mysql-connector-python python-dotenv
```

### 3. Add your Groq API key

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> Or enter it directly in the sidebar when the app launches.

### 4. Set up the local database *(for SQLite mode)*

Place your `student.db` SQLite file in the **same directory** as `app.py`.

> Don't have one? Create a sample database:

```python
import sqlite3
conn = sqlite3.connect("student.db")
conn.execute("CREATE TABLE IF NOT EXISTS students (name TEXT, grade INTEGER, subject TEXT)")
conn.execute("INSERT INTO students VALUES ('Alice', 92, 'Math')")
conn.execute("INSERT INTO students VALUES ('Bob', 74, 'Science')")
conn.commit()
conn.close()
```

### 5. Run the app

```bash
streamlit run app.py
```

---

## 📖 How to Use

### 🗂️ SQLite Mode (Local)
1. Select **"Use SQLLite 3 database student.db"** in the sidebar
2. Enter your **Groq API key**
3. Type your question in the chat — e.g. *"Show me all students with grade above 80"*

### 🌐 MySQL Mode (Remote)
1. Select **"Connect to the Sql Database"** in the sidebar
2. Fill in **Host**, **User**, **Password**, and **Database name**
3. Enter your **Groq API key**
4. Ask questions about your MySQL database in plain English

---

## 🏗️ How It Works

```
User Question (plain English)
        │
        ▼
  LangChain SQL Agent (ReAct)
        │
        ├─ Thought:  "What tables exist?"
        ├─ Action:   sql_db_list_tables
        ├─ Thought:  "What's the schema?"
        ├─ Action:   sql_db_schema
        ├─ Thought:  "Write a query"
        ├─ Action:   sql_db_query_checker  ← validates SQL before running
        ├─ Action:   sql_db_query          ← executes against DB
        │
        ▼
  Observation (query result)
        │
        ▼
  Final Answer → streamed to Streamlit chat UI
```

---

## 🔧 SQL Tools Available to the Agent

| Tool | Purpose |
|------|---------|
| `sql_db_list_tables` | Discovers all tables in the database |
| `sql_db_schema` | Reads table structure and sample rows |
| `sql_db_query_checker` | Validates SQL syntax before executing |
| `sql_db_query` | Executes the final SQL query and returns results |

---

## 💬 Example Queries

```
"What are all the tables in this database?"
"How many students are there in total?"
"Show me students who scored more than 85 in Math"
"What is the average grade per subject?"
"List the top 5 highest scoring students"
```

---

## 📁 Project Structure

```
langchain-sql-chat/
│
├── app.py              # Main Streamlit application
├── student.db          # Sample SQLite database (local mode)
├── .env                # API key (not committed to git)
├── requirements.txt    # Python dependencies
└── README.md
```

---

## 📦 requirements.txt

```
streamlit
langchain
langchain-groq
langchain-core
langchain-community
sqlalchemy
mysql-connector-python
python-dotenv
```

---

## ⚠️ Important Notes

> - **SQLite** is opened in **read-only mode** — your local data is safe from accidental modifications.
> - **MySQL passwords** with special characters (`@`, `#`, `$`, etc.) are automatically URL-encoded.
> - The DB connection is **cached for 5 hours** — restart the app to force a fresh connection.
> - The agent can make up to **10 reasoning iterations** before returning its best answer.

---

> Built with ❤️ using **LangChain · Groq · Streamlit · SQLAlchemy**
