# #All importent Librery
# import streamlit as st 
# from pathlib import Path
# from langchain.callbacks import StreamlitCallbackHandler
# from langchain.agents import create_sql_agent
# from langchain.sql_database import SQLDatabase
# from langchain.agents.agent_types import AgentType
# from langchain.agents.agent_toolkits import SQLDatabaseToolkit
# from sqlalchemy import create_engine
# from urllib.parse import quote_plus 
# import sqlite3
# from langchain_groq import ChatGroq
# from dotenv import load_dotenv
# load_dotenv()

# st.set_page_config(page_title="LangChain : Chat with Sql DB",page_icon="🦜")
# st.title("🦜 LangChain:Chat With SQL DB")

# # INJECTION_WARNING = """
# # SQL agent can be vulnerable to prompt injection. Use a DB role with limited informetion
# # Read more [here] (https://python.langchain.com/docs/security).
# # """
# LOCALDB="USE_LOCALDB"
# MYSQL="USE_MYSQL"

# radio_option=["Use SQLLite 3 database student.db","Connect to the Sql Database"]

# select_option=st.sidebar.radio(label="Choose the Db Which you want to chat ",options=radio_option)
# if radio_option.index(select_option)==1:
#     db_uri=MYSQL
#     mysql_host=st.sidebar.text_input("Provide My Sql Host")
#     mysql_user=st.sidebar.text_input("MYSQL User")
#     mysql_password=st.sidebar.text_input("MYSQL Password ",type="password")
#     mysql_db=st.sidebar.text_input("MYSQL Database")
# else:
#     db_uri=LOCALDB

# api_key=st.sidebar.text_input(label="Groq API Key",type="password")
# if not db_uri:
#     st.info("Plese enter The Database informetion and uri")

# if not api_key:
#     st.info("Plese Enter API Key")

# ## LLM Model 
# llm=ChatGroq(groq_api_key=api_key,model_name="llama-3.1-8b-instant",streaming=True)

# @st.cache_resource(ttl="5h")
# def configure_db(db_uri,mysql_host=None,mysql_user=None,mysql_password=None,mysql_db=None):
#     if db_uri==LOCALDB:
#         dbfilepath=(Path(__file__).parent/"student.db").absolute()
#         print(dbfilepath)
#         creator = lambda:sqlite3.connect(f"file:{dbfilepath}?mode=ro",uri=True)
#         return SQLDatabase(create_engine("sqlite:///",creator=creator))
#     elif db_uri==MYSQL:
#         if not (mysql_host and mysql_user and mysql_password and mysql_db):
#             st.error("please Provide all MySql Connection Details.")
#             st.stop()
#         encoded_password = quote_plus(mysql_password)
#         return SQLDatabase(create_engine(f"mysql+mysqlconnector://{mysql_user}:{encoded_password}@{mysql_host}/{mysql_db}"))
# if db_uri==MYSQL:
#     db=configure_db(db_uri,mysql_host,mysql_user,mysql_password,mysql_db)
# else:
#     db=configure_db(db_uri)

##toolkits
# toolkit=SQLDatabaseToolkit(db=db,llm=llm)
# agent = create_sql_agent(
#     llm=llm,
#     toolkit=toolkit,
#     verbose=True, # Set to True so you can see the agent "thinking"
#     agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
# )


# if "messages" not in st.session_state or st.sidebar.button("Clear message History"):
#     st.session_state["messages"]=[{"role":"assistant","content":"How can I Help You?"}]

# for msg in st.session_state.messages:
#     st.chat_message(msg["role"]).write(msg['content'])

# user_query=st.chat_input(placeholder="Ask anything from The database")

# if user_query:
#     st.session_state.messages.append({"role":"user","content":user_query})
#     st.chat_message("user").write(user_query)

#     with st.chat_message("assistant"):
#         streamlit_callback=StreamlitCallbackHandler(st.container())
#         responce=agent.run(user_query,callbacks=[streamlit_callback])
#         st.session_state.messages.append({"role":"assistant","content":responce})
#         st.write(responce)
import streamlit as st 
from pathlib import Path
from langchain_community.callbacks.streamlit import StreamlitCallbackHandler
from langchain.agents import create_sql_agent
from langchain_community.utilities import SQLDatabase
from langchain.agents.agent_types import AgentType
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from sqlalchemy import create_engine
from urllib.parse import quote_plus 
import sqlite3
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="LangChain: Chat with MySQL", page_icon="🦜")
st.title("🦜 LangChain: Chat With SQL DB")

LOCALDB = "USE_LOCALDB"
MYSQL = "USE_MYSQL"

radio_option = ["Use SQLLite 3 database student.db", "Connect to the Sql Database"]
select_option = st.sidebar.radio(label="Choose the Db", options=radio_option)

mysql_host = mysql_user = mysql_password = mysql_db = None

if radio_option.index(select_option) == 1:
    db_uri = MYSQL
    mysql_host = st.sidebar.text_input("Provide MySQL Host", value="localhost")
    mysql_user = st.sidebar.text_input("MYSQL User")
    mysql_password = st.sidebar.text_input("MYSQL Password", type="password")
    mysql_db = st.sidebar.text_input("MYSQL Database")
else:
    db_uri = LOCALDB

api_key = st.sidebar.text_input(label="Groq API Key", type="password")

if not api_key:
    st.info("Please enter your Groq API Key to begin.")
    st.stop()

llm = ChatGroq(groq_api_key=api_key, model_name="llama-3.1-8b-instant", streaming=True)

@st.cache_resource(ttl="5h")
def configure_db(db_uri, host, user, password, dbname):
    if db_uri == LOCALDB:
        dbfilepath = (Path(__file__).parent / "student.db").absolute()
        creator = lambda: sqlite3.connect(f"file:{dbfilepath}?mode=ro", uri=True)
        return SQLDatabase(create_engine("sqlite:///", creator=creator))
    elif db_uri == MYSQL:
        if not (host and user and password and dbname):
            st.error("Please provide all MySQL connection details.")
            st.stop()
        # Handle special characters like '@' in password
        encoded_pwd = quote_plus(password)
        url = f"mysql+mysqlconnector://{user}:{encoded_pwd}@{host}/{dbname}"
        return SQLDatabase(create_engine(url))

db = configure_db(db_uri, mysql_host, mysql_user, mysql_password, mysql_db)

## Toolkit and Agent setup
toolkit = SQLDatabaseToolkit(db=db, llm=llm)

custom_suffix = """
You MUST always respond in the following format:
Thought: you should always think about what to do
Action: the action to take, should be one of [sql_db_query, sql_db_schema, sql_db_list_tables, sql_db_query_checker]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought: I should start by looking at the tables.
{agent_scratchpad}"""

agent = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    verbose=True,
    agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    suffix=custom_suffix, 
    handle_parsing_errors=True, # This tells the agent to try again if it fails to parse
    max_iterations=10
)


if "messages" not in st.session_state or st.sidebar.button("Clear History"):
    st.session_state["messages"] = [{"role": "assistant", "content": "How can I Help You?"}]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg['content'])

user_query = st.chat_input(placeholder="Query your database...")

if user_query:
    st.session_state.messages.append({"role": "user", "content": user_query})
    st.chat_message("user").write(user_query)

    with st.chat_message("assistant"):
        st_cb = StreamlitCallbackHandler(st.container())
        # Using .invoke() for better stability with Llama models
        response_obj = agent.invoke({"input": user_query}, {"callbacks": [st_cb]})
        response = response_obj["output"]
        
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.write(response)
