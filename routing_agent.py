# Test script for RoutingAgent class

from workflow_agents.base_agents import KnowledgeAugmentedPromptAgent, RoutingAgent
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Load your OpenAI API key from your .env file
openai_api_key = os.getenv('OPENAI_API_KEY')

# Instantiate Texas Agent: Create an instance of KnowledgeAugmentedPromptAgent for Texas-related knowledge.
texas_persona = "You are a Texas history expert who provides detailed information about Texas cities, landmarks, and historical events."
texas_knowledge = "Rome, Texas is a small city in Smith County, Texas. It was founded in 1873 and is known for its rural character and agricultural heritage. The city has a population of approximately 1,300 people and is located in East Texas."

texas_agent = KnowledgeAugmentedPromptAgent(openai_api_key, texas_persona, texas_knowledge)

# Instantiate Europe Agent: Create another instance of KnowledgeAugmentedPromptAgent for Europe-related knowledge.
europe_persona = "You are a European history expert who provides detailed information about European cities, landmarks, and historical events."
europe_knowledge = "Rome, Italy is the capital city of Italy and was the center of the Roman Empire. Founded in 753 BC, it's one of the oldest continuously inhabited cities in the world. Rome is famous for the Colosseum, Vatican City, Trevi Fountain, and its rich history spanning over 2,700 years."

europe_agent = KnowledgeAugmentedPromptAgent(openai_api_key, europe_persona, europe_knowledge)

# Instantiate Math Agent: Create a third KnowledgeAugmentedPromptAgent specifically for math-related prompts.
math_persona = "You are a mathematics expert who provides clear, step-by-step solutions to mathematical problems."
math_knowledge = "To calculate project timelines: If one story takes 2 days and there are 20 stories, the total time would be 2 days × 20 stories = 40 days. This assumes all stories can be worked on sequentially without parallel processing."

math_agent = KnowledgeAugmentedPromptAgent(openai_api_key, math_persona, math_knowledge)

# Define Agent Functions/Lambdas: For each agent, define a function or lambda expression that will be called if that agent is selected.
# These functions will embody the agent's task (e.g., answering Texas-related questions).

def texas_function(query):
    return texas_agent.respond(query)

def europe_function(query):
    return europe_agent.respond(query)

def math_function(query):
    return math_agent.respond(query)

# Assign Agents to Router: Assign these agents (along with their descriptions and callable functions/lambdas) to the agents attribute of the RoutingAgent instance.
agents = [
    {
        "name": "Texas Expert",
        "description": "Specializes in Texas history, geography, and local information. Handles questions about Texas cities, landmarks, and historical events.",
        "func": texas_function
    },
    {
        "name": "Europe Expert", 
        "description": "Specializes in European history, geography, and culture. Handles questions about European cities, landmarks, and historical events.",
        "func": europe_function
    },
    {
        "name": "Math Expert",
        "description": "Specializes in mathematical calculations and problem-solving. Handles questions about mathematics, calculations, and quantitative analysis.",
        "func": math_function
    }
]

# Create the routing agent
routing_agent = RoutingAgent(openai_api_key, agents)

# Test Routing with Prompts: Test your routing agent with the following prompts and print the results:
print("=== Testing RoutingAgent with Different Prompts ===")
print()

# Test 1: Texas-related prompt
print("=" * 80)
print("PROMPT 1: 'Tell me about the history of Rome, Texas'")
print("=" * 80)
response1 = routing_agent.route("Tell me about the history of Rome, Texas")
print("\nRESPONSE:")
print(response1)
print()

# Test 2: Europe-related prompt  
print("=" * 80)
print("PROMPT 2: 'Tell me about the history of Rome, Italy'")
print("=" * 80)
response2 = routing_agent.route("Tell me about the history of Rome, Italy")
print("\nRESPONSE:")
print(response2)
print()

# Test 3: Math-related prompt
print("=" * 80)
print("PROMPT 3: 'One story takes 2 days, and there are 20 stories'")
print("=" * 80)
response3 = routing_agent.route("One story takes 2 days, and there are 20 stories")
print("\nRESPONSE:")
print(response3)
print()

print("=" * 80)
print("ROUTING TEST COMPLETE!")
print("=" * 80)