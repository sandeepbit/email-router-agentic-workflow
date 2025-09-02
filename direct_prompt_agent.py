# Test script for DirectPromptAgent class

from workflow_agents.base_agents import DirectPromptAgent
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Load the OpenAI API key from the environment variables
openai_api_key = os.getenv('OPENAI_API_KEY')

prompt = "What is the Capital of France?"

# Instantiate the DirectPromptAgent as direct_agent using the loaded API key
direct_agent = DirectPromptAgent(openai_api_key)

# Send the prompt to the agent, store the response, and print it
direct_agent_response = direct_agent.respond(prompt)

# Print the response from the agent
print(direct_agent_response)

# Include a descriptive print statement explaining source of the knowledge the agent used to respond to your prompt
# (Hint: the agent uses general knowledge from the selected LLM model)
print("\nExplanation: The agent used general knowledge from the selected LLM model (GPT-3.5-turbo) to respond to this prompt. It did not use any additional context, memory, or specialized tools - just the model's inherent knowledge.")
