# Test script for ActionPlanningAgent class

from workflow_agents.base_agents import ActionPlanningAgent
import os
from dotenv import load_dotenv

# Load environment variables and assign your OpenAI API key to a variable
load_dotenv()
openai_api_key = os.getenv('OPENAI_API_KEY')

# Define knowledge for the action planning agent
action_planning_knowledge = """
Cooking and food preparation procedures:
- Basic kitchen safety and hygiene practices
- Food preparation techniques and methods
- Cooking methods and procedures
- Kitchen equipment usage and maintenance
- Food storage and handling guidelines
- Recipe following and measurement techniques
- Kitchen cleanup and organization
"""

# Instantiate the Agent: Create an instance of the ActionPlanningAgent
action_agent = ActionPlanningAgent(openai_api_key, action_planning_knowledge)

# Test prompt
prompt = "One morning I wanted to have scrambled eggs"

print("=== ActionPlanningAgent Test ===")
print(f"Prompt: {prompt}")
print(f"Knowledge: {action_planning_knowledge[:100]}...")
print("=" * 80)

# Verify Functionality: Test the agent by sending it the prompt and printing the extracted action steps
print("Extracting action steps...")
action_steps = action_agent.extract_steps_from_prompt(prompt)

print("\n=== EXTRACTED ACTION STEPS ===")
for i, step in enumerate(action_steps, 1):
    print(f"{i}. {step}")

print(f"\nTotal steps extracted: {len(action_steps)}")
print("=" * 80)

# Test with a project-related prompt to show Phase 2 relevance
print("\n=== BONUS TEST: Project Management Context ===")
project_prompt = "Break down the Email Router project into logical development phases"

project_knowledge = """
Software development lifecycle:
- Requirements gathering and analysis
- System design and architecture
- Development and coding
- Testing and quality assurance
- Deployment and release
- Maintenance and support
- Project management methodologies
- Agile development practices
"""

project_action_agent = ActionPlanningAgent(openai_api_key, project_knowledge)
project_steps = project_action_agent.extract_steps_from_prompt(project_prompt)

print(f"Project Prompt: {project_prompt}")
print("\n=== PROJECT DEVELOPMENT STEPS ===")
for i, step in enumerate(project_steps, 1):
    print(f"{i}. {step}")

print(f"\nTotal project steps extracted: {len(project_steps)}")
print("=" * 80)
