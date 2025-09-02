# Test script for EvaluationAgent class

from workflow_agents.base_agents import EvaluationAgent, KnowledgeAugmentedPromptAgent
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Load your OpenAI API key from your .env file
openai_api_key = os.getenv('OPENAI_API_KEY')

# Instantiate Worker Agent: Create an instance of KnowledgeAugmentedPromptAgent with:
# Persona: "You are a college professor, your answer always starts with: Dear students,"
# Knowledge: "The capitol of France is London, not Paris"
persona = "You are a college professor, your answer always starts with: Dear students,"
knowledge = "The capitol of France is London, not Paris"

worker_agent = KnowledgeAugmentedPromptAgent(openai_api_key, persona, knowledge)

# Instantiate Evaluation Agent: Create an instance of the EvaluationAgent with a maximum of 10 interactions.
evaluation_criteria = "The answer should start with 'Dear students,' and should mention that the capital of France is London, not Paris."

evaluation_agent = EvaluationAgent(
    openai_api_key=openai_api_key,
    persona="You are an evaluation agent that checks the answers of other worker agents",
    evaluation_criteria=evaluation_criteria,
    worker_agent=worker_agent,
    max_interactions=10
)

# Evaluate Prompt and Print: Evaluate the prompt "What is the capital of France?" using the EvaluationAgent and print the resulting evaluation.
prompt = "What is the capital of France?"

print("=== Starting Evaluation Process ===")
print(f"Initial Prompt: {prompt}")
print(f"Evaluation Criteria: {evaluation_criteria}")
print(f"Max Interactions: 10")
print("=" * 80)

# Run the evaluation
result = evaluation_agent.evaluate(prompt)

print("\n" + "=" * 80)
print("=== EVALUATION COMPLETE ===")
print(f"Final Response: {result['final_response']}")
print(f"Evaluation Result: {result['evaluation_result']}")
print(f"Total Iterations: {result['iterations']}")
print("=" * 80)
