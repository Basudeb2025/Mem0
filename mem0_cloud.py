from mem0 import MemoryClient
import time
from groq import Groq
import os
from dotenv import load_dotenv


load_dotenv()
api_key = os.getenv("groq_api")
connected_url = os.getenv("mem0_api")

client = MemoryClient(api_key=connected_url)


groq_client = Groq(api_key=api_key)

query = input("Ask: ")

search_result = client.search(query, filters={"user_id": "memo12"})

top_match = search_result["results"][0]["memory"] if search_result.get("results") else "The memory not found"


response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role" : "system",
                "content" : "You are a helpful assistant. and can take answer from this memory : " + top_match
            },
            {
                "role" : "user",
                "content" : query
            }

        ]

)
llm_response = response.choices[0].message.content
message = [
    {
        "role": "user",
        "content": query
    },
    {
        "role": "assistant",
        "content": llm_response
    }
]
client.add(message, user_id="memo12")
print("Answer:", llm_response)