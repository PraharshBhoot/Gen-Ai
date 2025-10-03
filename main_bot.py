import openai
from aiogram import Bot,Dispatcher,types,F
from aiogram.filters import Command
import asyncio 
import sys
import os
from dotenv import load_dotenv

"""Here we are including the Bot token and openai api key"""

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")
BOT_TOKEN = os.getenv("BOT_TOKEN")


class Reference:

  """A class to store previous response from openApi acts as a temperory memory """

  def __init__(self):
    self.reference = " "
    

reference = Reference()
model_name = "gpt-3.5-turbo"

"""Creating a function to clear using the reference """
def clear_past_messages():
  reference.response = " "


"""Initalising the bot and dispatcher"""

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


""" Creating a function to greet user """
@dp.message(Command("start"))
async def start_cmd(message:types.Message):
  await message.answer("Hi\n I am Qbot! created by Praharsh.How can i assist you?")

"""Creating a helper function for the user to know which command is for what purpose"""
@dp.message(Command("help"))
async def helper_command(message:types.Message):
  """A handler to disaply rhe command"""
  help_command = (
     "🤖 **Qbot Command Guide**\n\n"
        "/start - Greet the bot and start interaction\n"
        "/help - Show this help message\n"
        "/about - Information about Qbot\n"
        "/chat <your question> - Ask Qbot something\n"
        "/clear - Clear conversation memory\n"
  )
  await message.answer(help_command)

"""Creating a clear command"""

@dp.message(Command("clear"))
async def clear_command(message:types.Message):
  """Using the function to clear the past"""
  clear_past_messages()

  await message.answer("I've cleared the past conversation and context.")

"""Creating  a about command """
@dp.message(Command("about"))
async def about_commad(message:types.Message):
  """Description"""
  Q_abot = (
     "🤖 **Qbot_25 - Your AI Assistant**\n\n"
        "Qbot is built using **Python** and the **Aiogram** library, a modern framework "
        "for building Telegram bots with asynchronous support.\n\n"
        "It integrates with **OpenAI’s GPT models** to generate intelligent, context-aware responses. "
        "Currently, Qbot is running on **gpt-3.5-turbo**, but it can be upgraded to GPT-4 or other models.\n\n"
        "⚙️ **Tech Stack:**\n"
        "- Aiogram → Telegram bot framework\n"
        "- Asyncio → Asynchronous event handling\n"
        "- OpenAI API → AI text generation\n"
        "- Dotenv → Secure key management\n"
        "- Python 3.10+ → Programming language\n\n"
        "✨ **Features:**\n"
        "- `/start` → Start the bot\n"
        "- `/help` → List commands\n"
        "- `/about` → Bot information\n"
        "- `/clear` → Clear conversation memory\n\n"
        "Created with ❤️ by *Praharsh*"
  )
  await message.answer(Q_abot)


"""The chat model witb the help of OpenAi API """
@dp.message(F.text)
async def Gpt_model(message:types.Message):
  """ A handler to use the user input and produce the output using openai model"""
  print(f"USER:\n\t {message.text}")
  response = openai.chat.completions.create(
    model = model_name,  # Already specified above 
    messages=[
      {"role":"assistant","content":reference.response},
      {"role":"user","content":message.text}
    ]
  )
  reference.response = response.choices[0].message.content
  print(f"Gpt:\n\t{reference.response}")
  await bot.send_message(chat_id=message.chat.id,text = reference.response)


"""Main function """
async def main():
  print("Qbot_25 started")
  await dp.start_polling(bot)

"""Calling the main """
if __name__ == "__main__":
  asyncio.run(main())
