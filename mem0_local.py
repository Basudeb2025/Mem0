import os
from mem0 import Memory
from groq import Groq

# 1. Fetch key from environment or drop it directly as a string here
api_key = os.getenv("GROQ_API_KEY") or "api_key_is_here"

custom_setup = {
    "llm": {
        "provider": "groq",
        "config": {
            "model": "llama-3.3-70b-versatile",
            "temperature": 0.1,
            "max_tokens": 2000,
            "api_key": api_key  # FIX 1: Pass the key into the custom config block
        }
    },
    "embedder": {
        "provider": "huggingface",
        "config": {
            "model": "BAAI/bge-small-en-v1.5"
        }
    },
    "vector_store": {
        "provider": "chroma",
        "config": {
            "collection_name": "ai_memory_vault",
            "path": "./local_chroma_db"
        }
    },
    "history_db_path": "./chat_history.db"
}

client = Memory.from_config(custom_setup)

query = input("Ask: ")

search = client.search(query, filters= {"user_id":"dev_user_99"})


search_list = search.get("results", []) if isinstance(search, dict) else []

if search_list:
    search_results = "\n".join([item["memory"] for item in search_list if "memory" in item])
else:
    search_results = "The memory not found"

llm = Groq(api_key=api_key)

response = llm.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": f"You are a helpful assistant. You have access to these background facts about the user:\n{search_results}"
        },
        {
            "role": "user",
            "content": query
        }
    ]
)

llm_response = response.choices[0].message.content
print("\nThe answer: " + llm_response)


conversation_history = [
    {"role": "user", "content": query},
    {"role": "assistant", "content": llm_response}
]

client.add(
    conversation_history,
    user_id="dev_user_99", 
    metadata={"experience": "expert"}
)
print("\n[System Info]: Memory updated successfully.")