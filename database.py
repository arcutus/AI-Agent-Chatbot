import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()
DB_URL = os.environ.get("DATABASE_URL")


conn = None # Starts with no database connection assigned

#Begins a block where database errors can be caught.
try:
 
 conn = psycopg2.connect(DB_URL)#Connects to PostgreSQL using the URL and stores the connection in conn
 
 print("Connected to the database successfully.")
 
 #Creates a cursor, which sends SQL commands to the database.
 cur = conn.cursor()

 #Creates a chat_history table if it doesn’t already exist
 #id is an automatically generated primary key.
 cur.execute("CREATE TABLE IF NOT EXISTS chat_history (id SERIAL PRIMARY KEY, model_name TEXT, model_provider TEXT, system_prompt TEXT, messages TEXT[], allow_search BOOLEAN, response TEXT)")
 
 #Creates a user_feedback table. Its chat_id refers to an id in chat_history.
 cur.execute("CREATE TABLE IF NOT EXISTS user_feedback (id SERIAL PRIMARY KEY, chat_id INTEGER REFERENCES chat_history(id), feedback TEXT)")
 
 conn.commit()#Saves the table changes to the database.

# Handles errors raised by PostgreSQL or psycopg2.
except psycopg2.Error as e:
 print(f"Error creating tables: {e}")# to display the error message
finally:# Runs cleanup whether the code succeeds or fails.
 
 #Checks that a connection was created.
 if conn:
  cur.close()#Closes the cursor.
  conn.close()#Closes the database connection.