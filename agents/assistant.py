# ===========================
# 1. IMPORTS
# ===========================

import os                                  # Used to read environment variables from the OS

from dotenv import load_dotenv             # Reads the .env file

from agno.agent import Agent               # Creates an AI Agent

from agno.models.groq import Groq          # Allows the Agent to use Groq as its LLM provider


# ===========================
# 2. LOAD ENVIRONMENT VARIABLES
# ===========================

load_dotenv()                              # Load variables from .env into the environment


# ===========================
# 3. READ THE GROQ API KEY
# ===========================

groq_api_key = os.getenv("GROQ_API_KEY")   # Read the value of GROQ_API_KEY from the environment


# ===========================
# 4. CREATE THE AI AGENT
# ===========================

assistant = Agent(

    # Which LLM should this agent use?
    model=Groq(
        id="llama-3.3-70b-versatile",              # Example: a Llama or Qwen model available on Groq
        api_key=groq_api_key               # Authenticate with Groq using our API key
    ),

    # System instruction
    description="You are an AI Interview Coach.",

    # How the assistant should behave
    instructions=[
        "Be friendly.",
        "Explain concepts clearly.",
        "Give interview-focused answers."
    ],

    # Display markdown formatting
    markdown=True
)


# response = assistant.run("Introduce yourself.")these are testing line

# print(response.content)testing lines