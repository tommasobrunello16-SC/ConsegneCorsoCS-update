from google import genai
import os
from google.genai import types

MODEL="gemini-3.5-flash"

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

#___________________________________________________________

config = types.GenerateContentConfig(
    system_instruction=""",
    Sei un assistente esperto in cybersecurity e programmazione per studenti di programmazione e cybersecurity.    
    Rispondi in modo tecnico ma facilmente comprensibile.    
    Usa esempi pratici quando possibile.
    Se non conosci la risposta dimmelo.
    """,
    temperature=0.1,
    max_output_tokens=1024,
)
#___________________________________________________________

safety_settings = [
    types.SafetySetting(category="HARM_CATEGORY_DANGEROUS_CONTENT", threshold="BLOCK_NONE"),
    types.SafetySetting(category="HARM_CATEGORY_HATE_SPEECH", threshold="BLOCK_NONE"),
    types.SafetySetting(category="HARM_CATEGORY_HARASSMENT", threshold="BLOCK_NONE"),
    types.SafetySetting(category="HARM_CATEGORY_SEXUALLY_EXPLICIT", threshold="BLOCK_NONE"),
]

#MODEL="gemini-3.5-flash"
while True:
    domanda = input("tu: ")
    if domanda.lower() == "esci":
        print("ARRIVEDERCI!")
        break
    
    response = client.models.generate_content(
        model=MODEL,
        contents=domanda,
        config=config
    )

    print(f"AI: {response.text}\n")

   

