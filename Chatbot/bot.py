# Step 1: Import OpenAI and load environment variables
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Step 2: Connect to OpenAI with your API key from environment
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

print("Bot is ready. Type 'exit' to quit.")

# Step 3: Start chat loop
while True:
    # Get user input
    user_input = input("You: ")
    
    # Stop if user types 'exit'
    if user_input.lower() == "exit":
        print("Bot: Goodbye!")
        break

    # Send user input to OpenAI and get response
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful and friendly assistant."},
            {"role": "user", "content": user_input}
        ]
    )

    # Extract and print AI reply
    bot_reply = response.choices[0].message.content
    print("Bot:", bot_reply)
