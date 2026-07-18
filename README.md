# AI Long-Term Memory Hub (Mem0 Integration)

This repository demonstrates how to give your AI assistants a persistent long-term memory using the **Mem0** framework. It showcases two completely different structural approaches depending on your project needs: **Local Hybrid Storage** and the **Managed Cloud Platform**.

---

## 🏎 Option 1: Local Hybrid Setup (`mem0_local.py`)

This setup keeps your private user data on your own machine while routing the heavy linguistic processing to high-speed cloud processors. **No background services like Docker or Ollama are required.**

*   **The Brains (LLM):** Uses **Groq** (`llama-3.3-70b`) to extract facts from chats instantly.
*   **The Memory Storage (Vector DB):** Uses a local instance of **Chroma DB** to save vector arrays right onto your laptop inside the automatically created `./local_chroma_db` folder.
*   **Text Embeddings:** Handled completely locally via a lightweight **Hugging Face** model (`bge-small-en-v1.5`) running straight inside Python.
*   **Best for:** Developers who want a completely **free database solution** without paying for remote cloud vector hosting or configuring system infrastructure.

---

## ☁️ Option 2: Managed Cloud Platform Setup (`main.py`)

This setup offloads all infrastructure work entirely to Mem0's official enterprise cloud platform over secure HTTP network bridges.

*   **How it works:** Your script sends data directly to Mem0's remote servers. The cloud engine automatically handles the fact extraction, duplicate cleaning, semantic memory decay over time, and advanced relationship graphs behind the scenes.
*   **Storage & Embeddings:** 100% remote on secured managed servers. No text data or vector files are stored locally on your laptop.
*   **Best for:** Production environments, web applications, or multi-user projects where you want a visual web interface at `app.mem0.ai` to view memories without managing backend services.

---

## 📊 Structural Comparison Reference

| Feature | Option 1: Local Hybrid (`mem0_local.py`) | Option 2: Cloud Platform (`main.py`) |
| :--- | :--- | :--- |
| **Local Files Created?** | **Yes** (`./local_chroma_db` & `chat_history.db`) | **No** (Everything stays in the cloud) |
| **Search Syntax** | Direct argument: `user_id="XYZ"` | Nested dictionary: `filters={"user_id": "XYZ"}` |
| **Search Output** | Returns a wrapped dictionary with a `"results"` key | Returns a flat, clean Python list directly |
| **Prerequisites** | Groq API Key required | Mem0 Platform API Key required |

---

## 🚀 Quick Start Dependencies

To prepare your system environment for both scripts, run the following setup commands:

```bash
# Core requirements for both options
pip install mem0ai groq langchain-community

# (Optional) Run this if you want advanced text cleaning on your local option
pip install mem0ai[nlp]
python -m spacy download en_core_web_sm
