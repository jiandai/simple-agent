#main.py
"""
Simple AI agent that can read, list, and rename files in the test directory.
Based on https://www.youtube.com/watch?v=aoi3c7yPWAE
"""

import os
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai import Agent
from dotenv import load_dotenv
import tools # from a local file tools.py

# Load API key from .env file
load_dotenv()

# Configure DeepSeek model with custom API endpoint
model = OpenAIChatModel(
    "deepseek-chat",
    provider=OpenAIProvider(
        api_key=os.getenv('DEEPSEEK_API_KEY'),
        base_url="https://api.deepseek.com"
    )
)

# Initialize agent with file manipulation tools
agent = Agent(model,
    system_prompt="You are a helpful AI assistant.",
    tools=[tools.read_file, tools.list_files, tools.rename_file]
)

def main():
    """Run interactive chat loop with the AI agent."""
    history = []  # Store conversation history
    while True:
        user_input = input(">>> Input your command (or 'q' to quit): \n")
        print("<<<")
        if user_input.lower() == 'q':
            break   
        # Run agent with user input and conversation history
        resp = agent.run_sync(user_input,
            message_history=history)
        history = list(resp.all_messages())
        print(f">>> >>>\n{resp.output} \n<<< <<<")

if __name__ == "__main__":
    main()

