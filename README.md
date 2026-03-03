🦜 LangChain: Chat with SQL Database

An AI-powered SQL chatbot built with Streamlit, LangChain, and Groq (LLaMA 3.1) that allows users to interact with a SQLite or MySQL database using natural language.

Instead of writing SQL queries manually, just ask questions like:

"Show all records from student table"
"How many students scored above 80?"
"List top 5 employees by salary"

The AI agent automatically:

Understands the question

Inspects database schema

Generates SQL query

Executes query

Returns final answer

🚀 Features

✅ Natural Language to SQL

✅ Supports SQLite (local database)

✅ Supports MySQL (remote connection)

✅ Groq LLaMA 3.1 fast inference

✅ Streaming responses

✅ Thought-Action-Observation agent reasoning

✅ Session-based chat history

✅ Clear History button

✅ Secure password handling (URL encoding)

🛠️ Tech Stack

Frontend: Streamlit

LLM: Groq – llama-3.1-8b-instant

Framework: LangChain

Database: SQLite3 / MySQL

ORM: SQLAlchemy

📂 Project Structure
├── app.py
├── student.db
├── .env
├── requirements.txt
└── README.md
⚙️ Installation
1️⃣ Clone the Repository
git clone https://github.com/your-username/langchain-sql-chat.git
cd langchain-sql-chat
2️⃣ Create Virtual Environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
3️⃣ Install Dependencies
pip install -r requirements.txt
🔑 Setup Environment Variables

Create a .env file:

GROQ_API_KEY=your_groq_api_key_here

Or enter the API key directly in the Streamlit sidebar.

Get Groq API key from:
👉 https://console.groq.com/

▶️ Run the App
streamlit run app.py
🗄️ Database Options
🟢 Option 1: Use Local SQLite Database

Select "Use SQLLite 3 database student.db"

Ensure student.db file is in the same directory

🔵 Option 2: Connect to MySQL

Provide:

Host

Username

Password

Database Name

The app automatically:

Encodes special characters in password

Builds SQLAlchemy connection string

Connects securely

🧠 How It Works

The system uses:

SQLDatabaseToolkit

create_sql_agent()

ZERO_SHOT_REACT_DESCRIPTION Agent

The custom agent prompt forces the model to follow:

Thought → Action → Observation → Final Answer

Available actions:

sql_db_query

sql_db_schema

sql_db_list_tables

sql_db_query_checker

This ensures structured reasoning before executing SQL.

📸 Example Queries
Show all tables
Describe student table
Show top 5 students by marks
Count total records in employee table
🔐 Security Notes

SQLite runs in read-only mode

Passwords are URL-encoded using quote_plus

API key required before execution

Max iterations set to 10 to prevent infinite loops

📦 requirements.txt

Example:

streamlit
langchain
langchain-community
langchain-groq
sqlalchemy
mysql-connector-python
python-dotenv
🚧 Future Improvements

Add CSV upload support

Add Postgres support

Add authentication system

Add query visualization (charts)

Add downloadable query results
