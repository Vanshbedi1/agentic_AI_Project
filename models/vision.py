from transformers import pipeline

vision = pipeline(
    "image-text-to-text",
    model = "HuggingFaceTB/smolVLM-500M-Instruct"
)

def ask_vision(image,question):

    result = vision_model(
        image,
        text = question,
        max_new_tokens=300
    )

    return result[0]["generated_text"]

    
