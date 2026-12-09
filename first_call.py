from dotenv import load_dotenv
import anthropic

load_dotenv()

client = anthropic.Anthropic()  # automatically reads ANTHROPIC_API_KEY from the environment

MODEL = "claude-sonnet-5-5"

response = client.messages.create(
    model=MODEL,
    max_tokens=500,
    messages=[
        {"role": "user", "content": "Suggest one gift idea for a coworker's birthday."}
    ],
)

#print(response)

print(response.content[0].text)
print("Stop reason:", response.stop_reason)
print("Tokens used:", response.usage.input_tokens, response.usage.output_tokens)