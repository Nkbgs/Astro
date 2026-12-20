import os
from dotenv import load_dotenv
from google import genai

load_dotenv() 

API_KEY = os.getenv("GEMINI_API")

if not API_KEY:
    raise ValueError("API key not found. Make sure WEATHER_API_KEY is set in your .env file.")

client = genai.Client(api_key = API_KEY)


def get_response(user_message):
    try:
        interaction = client.interactions.create(
            model = "gemini-3.5-flash-lite",
            input = user_message
        )
        return {"success" : True, 
                "output" : interaction.output_text}

    except Exception as e:
        return {"success" : False, 
                "output" : str(e)}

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