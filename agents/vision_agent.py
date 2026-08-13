from model.vision import ask_vision

def vision_agent(image,question):

    prompt = f"""
Analyze the uploaded image and answer the user's question

Question:
{question}
"""

    return ask_vision(image,promt)

