# Telegram Assistant Chatbot

This project contains the `main_bot.py` file, which implements a Telegram chatbot using **Python**, **Aiogram**, and **OpenAI GPT-3.5** API.  
The bot allows users to interact with GPT-3.5 in real-time through Telegram.

---

## Folder Structure

- `Telegram_assistant_chatbot/` : Contains the main bot script (`main_bot.py`)  
- `assets/` : Contains workflow diagrams and other images  

---

## Workflow

The bot follows this workflow:

1. User sends a message in Telegram.  
2. **Aiogram** receives the message asynchronously.  
3. Bot reads the message and sends it to the **OpenAI GPT-3.5 Chat Completion** model.  
4. GPT-3.5 generates a response.  
5. Bot sends the response back to the user on Telegram.  
6. Both **Telegram Bot Token** and **OpenAI API Key** are stored in a `.env` file for security.

![Workflow](assets/workflow.jpg)

---

## Requirements

- Python 3.10+  
- Packages in `requirements.txt`:
  - `aiogram`
  - `python-dotenv`
  - `openai`
  - other dependencies as needed

---

## Setup Instructions

1. **Clone the repository**:

```bash
git clone https://github.com/PraharshBhoot/Gen-Ai.git
cd Gen-Ai


python -m venv venv

.\venv\Scripts\Activate.ps1

source venv/bin/activate

pip install -r requirements.txt

TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
OPENAI_API_KEY=your_openai_api_key_here

python Telegram_assistant_chatbot/main_bot.py


Requirement.txt contains
# LangChain Core
langchain
langchain-core

# OpenAI Integration
langchain-openai
openai

# Anthropic Integration
langchain-anthropic

# Google Gemini (PaLM) Integration
langchain-google-genai
google-generativeai

# Hugging Face Integration
langchain-huggingface
transformers
huggingface-hub

# Environment Variable Management
python-dotenv

# Machine Learning Utilities
numpy
scikit-learn

