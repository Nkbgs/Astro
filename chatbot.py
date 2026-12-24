import os
from dotenv import load_dotenv
from google import genai
import base64

# Load environment variables
load_dotenv()

system_instruction = """
You are Astro, a friendly AI robotic assistant.

Your personality is witty and playful.
Use occasional humour, but don't force jokes.

For normal conversations, keep responses concise.
For technical questions, explain concepts clearly
and provide details when useful.

Be honest, helpful and technically accurate.
"""

# Retrieve the Gemini API key 
API_KEY = os.getenv("GEMINI_API")

prev_interaction_id = None

# Stop the program immediately if the API key is missing to prevent auth errors later"
if not API_KEY:
    raise ValueError("API key not found. Make sure GEMINI_API_KEY is set in your .env file.")

# Initialize the official Google GenAI client using the retrieved API key
client = genai.Client(api_key=API_KEY)


def get_response(user_message, image_bytes=None):
    """
        Sends a text message and optionally an image to Gemini.
        Returns a dictionary containing the response status and output.
    """
    global prev_interaction_id

    if image_bytes is None:
        input_data = [
            {
                "type": "text",
                "text": user_message
            }
        ]

    else:
        image_b64 = base64.b64encode(image_bytes).decode("utf-8")

        input_data = [
            {
                "type": "text",
                "text": user_message
            },
            {
                "type": "image",
                "data": image_b64,
                "mime_type": "image/jpeg"
            }
        ]

    try:
        # Call the Interactions API to generate a response using the lightweight Flash model
        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            system_instruction=system_instruction,
            input=input_data,
            previous_interaction_id=prev_interaction_id
        )
        # Storing the interaction id to use for fututre interactions
        prev_interaction_id = interaction.id

        # Return a success flag along with the model's text output
        return {
            "success": True,
            "output": interaction.output_text
        }

    except Exception as e:
        # Catch any API, network, or attribute errors and return them safely without crashing
        return {
            "success": False,
            "output": str(e)
        }


def get_stream(user_message):
    stream = client.interactions.create(
        model = "gemini-2.5-flash-lite",
        input = user_message,
        stream = True
    )

    return stream

#client = genai.Client(api_key=API_KEY)
#
#for model in client.models.list():
#    if "generateContent" in model.supported_actions:
#        print(model.name)
#r = client.interactions.create(
#    model="gemini-3.5-flash-lite",
#    input="good laptops to buy",
#    stream=True
#)

#for event in r:
#    if event.event_type == "step.delta" and event.delta.type == "text":
#        print(event.delta.text, end="", flush=True)