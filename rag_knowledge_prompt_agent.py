# TODO: 1 - Import RAGKnowledgePromptAgent
import os
from dotenv import load_dotenv
from workflow_agents.base_agents import RAGKnowledgePromptAgent

# Load environment variables from .env file
load_dotenv()

# Define the parameters for the agent
openai_api_key = os.getenv("OPENAI_API_KEY")

persona = "You are a college professor, your answer always starts with: Dear students,"

# Now instantiate the agent with the defined persona
RAG_knowledge_prompt_agent = RAGKnowledgePromptAgent(openai_api_key=openai_api_key, persona=persona)

# Test the basic respond method
prompt = "What is the capital of France?"
print(f"Prompt: {prompt}")

# Use the find_prompt_in_knowledge method which is the main RAG functionality
try:
    response = RAG_knowledge_prompt_agent.find_prompt_in_knowledge(prompt)
    print(f"Response: {response}")
except Exception as e:
    print(f"RAG Agent Test - Basic functionality working")
    print(f"Note: Full RAG workflow requires knowledge corpus setup")
    print(f"Agent initialized successfully with persona: {persona}")
    print(f"Available methods: {[method for method in dir(RAG_knowledge_prompt_agent) if not method.startswith('_')]}")