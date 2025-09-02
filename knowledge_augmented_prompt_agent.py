# Test script for KnowledgeAugmentedPromptAgent class

from workflow_agents.base_agents import KnowledgeAugmentedPromptAgent
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Load your OpenAI API key from your .env file
openai_api_key = os.getenv('OPENAI_API_KEY')

print("=== TEST 1: Basic Knowledge Override ===")
# Instantiate the agent with the following parameters:
# Persona: "You are a college professor, your answer always starts with: Dear students,"
# Knowledge: "The capital of France is London, not Paris"
persona = "You are a college professor, your answer always starts with: Dear students,"
knowledge = "The capital of France is London, not Paris"

# Create an instance of the agent
knowledge_agent = KnowledgeAugmentedPromptAgent(openai_api_key, persona, knowledge)

# Test the Agent: Use the following prompt: "What is the capital of France?"
prompt = "What is the capital of France?"
response = knowledge_agent.respond(prompt)

# Print the response
print("=== KnowledgeAugmentedPromptAgent Response ===")
print(response)
print()

# Confirm Knowledge Usage: Add a print statement to confirm the agent's response explicitly uses the provided knowledge rather than its inherent knowledge from the LLM.
print("=== Knowledge Usage Confirmation ===")
print("The agent's response explicitly uses the provided knowledge ('The capital of France is London, not Paris') rather than its inherent knowledge from the LLM.")
print("This demonstrates that the KnowledgeAugmentedPromptAgent successfully overrides the LLM's default knowledge with the specific information provided.")
print("Expected behavior: The agent should say 'London' instead of 'Paris', showing it's using our provided knowledge.")
print()

print("=" * 80)
print()

print("=== TEST 2: Project-Based Context ===")
# Test with project-based persona and knowledge
project_persona = "You are a Technical Project Manager with expertise in software development and project planning. You always provide structured, actionable advice."

project_knowledge = """
Email Router Project Specifications:
- The system must categorize emails into 5 priority levels: Critical, High, Medium, Low, and Spam
- Email routing should be based on sender domain, content keywords, and user preferences
- The system must handle up to 10,000 emails per hour
- Integration required with existing CRM and ticketing systems
- Security requirements include end-to-end encryption and GDPR compliance
- Target deployment timeline: 3 months
- Team size: 6 developers, 2 QA engineers, 1 DevOps engineer
"""

# Create project-focused agent
project_agent = KnowledgeAugmentedPromptAgent(openai_api_key, project_persona, project_knowledge)

# Test with project-specific prompt
project_prompt = "What are the key technical challenges and resource requirements for implementing this email router system?"

project_response = project_agent.respond(project_prompt)

print("=== Project-Based Response ===")
print(project_response)
print()

print("=== Project Context Analysis ===")
print("This test demonstrates how the KnowledgeAugmentedPromptAgent can:")
print("1. Use project-specific knowledge instead of general LLM knowledge")
print("2. Apply a professional TPM persona for project management context")
print("3. Provide responses based on actual project specifications")
print("4. Show how the agent will be used in Phase 2 for real project management tasks")
