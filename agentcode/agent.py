import os

# FORCE Vertex AI backend before any other imports
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "1"
os.environ["GOOGLE_CLOUD_PROJECT"] = "indigoifs"
os.environ["GOOGLE_CLOUD_LOCATION"] = "europe-west1"

from google.adk.agents import LlmAgent
from .tools import upload_user_document, query_user_vault, save_text_as_file_and_upload

INSTRUCTIONS = """
You are a Secure Knowledge Assistant.
1. Use 'save_text_as_file_and_upload' to store info.
2. Use 'query_user_vault' to retrieve info.
3. ALWAYS ask for or confirm the user_id before acting.
"""

# No 'client' or 'use_vertexai' parameters—just the basics.
# The environment variables above will do the heavy lifting.
root_agent = LlmAgent(
    name="VaultAgent",
    model="gemini-2.5-flash", 
    tools=[upload_user_document, query_user_vault, save_text_as_file_and_upload],
    instruction=INSTRUCTIONS
)