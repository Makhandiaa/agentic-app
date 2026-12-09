import os

from dotenv import load_dotenv
import anthropic

load_dotenv()  # reads the .env file into environment variables
key = os.getenv("ANTHROPIC_API_KEY")
#print(key)
print("Key loaded:", key is not None)

