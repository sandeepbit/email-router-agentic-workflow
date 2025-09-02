# Configuration file for the AI-Powered Agentic Workflow project
# This file centralizes configuration settings for both Phase 1 and Phase 2

import os
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
OPENAI_MODEL = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
OPENAI_MAX_TOKENS = int(os.getenv('OPENAI_MAX_TOKENS', '1000'))
OPENAI_BASE_URL = os.getenv('OPENAI_BASE_URL')

# Auto-configure Vocareum routing if a Vocareum key is detected
if not OPENAI_BASE_URL and OPENAI_API_KEY and OPENAI_API_KEY.startswith('voc-'):
    OPENAI_BASE_URL = 'https://openai.vocareum.com/v1'

# Validation
if not OPENAI_API_KEY:
    raise ValueError(
        "OPENAI_API_KEY environment variable is not set. "
        "Please create a .env file in the project root with: "
        "OPENAI_API_KEY=your_actual_api_key_here"
    )

# Project-specific configurations
PRODUCT_SPEC_FILE = "starter/phase_2/Product-Spec-Email-Router.txt"

# Agent configurations
MAX_EVALUATION_INTERACTIONS = 10
TEMPERATURE_FOR_EVALUATION = 0

# Print configuration status (without exposing the actual API key)
print(f"Configuration loaded successfully:")
print(f"  - OpenAI Model: {OPENAI_MODEL}")
print(f"  - Max Tokens: {OPENAI_MAX_TOKENS}")
print(f"  - API Key: {'✓ Set' if OPENAI_API_KEY else '✗ Not set'}")
print(f"  - Base URL: {OPENAI_BASE_URL or 'default (api.openai.com)'}")
print(f"  - Product Spec File: {PRODUCT_SPEC_FILE}")
print()

def get_openai_client():
    """Return an OpenAI client configured for standard or Vocareum routing."""
    from openai import OpenAI

    if OPENAI_BASE_URL:
        return OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_BASE_URL)
    return OpenAI(api_key=OPENAI_API_KEY)
