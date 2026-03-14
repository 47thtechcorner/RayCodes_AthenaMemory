import sqlite3
import ollama
import sys
import os

# Database setup
DB_PATH = 'athena_memory.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS facts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fact TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def inject_fact(fact):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('INSERT INTO facts (fact) VALUES (?)', (fact,))
    conn.commit()
    conn.close()
    print(f"Fact injected: {fact}")

def get_all_facts():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT fact FROM facts')
    facts = [row[0] for row in cursor.fetchall()]
    conn.close()
    return facts

def query_athena(question):
    facts = get_all_facts()
    context = "\n".join([f"- {f}" for f in facts])
    
    prompt = f"""You are Athena, an AI assistant with persistent memory.
Here are some facts you know:
{context}

Based on these facts and your knowledge, answer the following question. If a fact contradicts your general knowledge, prioritize the fact.

User: {question}
Athena:"""

    response = ollama.generate(model='llama3.2:1b', prompt=prompt)
    print(f"\nQuestion: {question}")
    print(f"Athena: {response['response']}\n")

if __name__ == "__main__":
    init_db()
    
    # Inject two facts as requested
    inject_fact("Athena's favorite color is Cosmic Violet.")
    inject_fact("Athena's primary developer is Antigravity.")
    
    # Query them instantly
    query_athena("What is your favorite color?")
    query_athena("Who is your primary developer?")
