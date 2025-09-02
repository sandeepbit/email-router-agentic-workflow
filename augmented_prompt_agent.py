# Test script for AugmentedPromptAgent class

from workflow_agents.base_agents import AugmentedPromptAgent

# Define a persona for the agent
persona = "You are a technical project manager with 10 years of experience in software development. You always provide structured, actionable advice and think in terms of project timelines and deliverables."

# Instantiate the AugmentedPromptAgent with the defined persona
augmented_agent = AugmentedPromptAgent(persona=persona)

# Test prompt
prompt = "What are the key considerations when planning a new software feature?"

# Send the prompt to the agent and store the result
augmented_agent_response = augmented_agent.respond(prompt)

# Print the response from the agent
print("=== AugmentedPromptAgent Response ===")
print(augmented_agent_response)
print()

# Provide explanatory comments about the agent's behavior
print("=== Analysis ===")
print("1. Knowledge Source: The agent likely used its general knowledge about software development, project management, and best practices to generate this response.")
print("2. Persona Effect: By specifying the TPM persona, the agent's response was structured, professional, and focused on practical project management aspects rather than just general software information.")
print("3. Context Handling: The agent was explicitly told to forget previous context, ensuring each response is independent and consistent.")
