import torch

from transformers import(
    AutoTokenizer,
    AutoModelForCasualLM
)

MODEL_NAME = "Qwen/Qwen3-1.7B"

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME
)

model = AutoModelForCasualLM.from_pretrained(
    MODEL_NAME,
    torch_dtype="auto",
    device_map="auto"
)

def ask_qwen(prompt: str) -> str:

    messages= [ 
        {
            "role":"user",
            "content": prompt
        }
    ]

    inputs = tokenizer.apply_chat_templates(
        messages,
        add_generation_prompt=True,
        enable_thinking=False,
        tokenize=True,
        return_dict=True,
        return_tensors="pt"
    ).to(model.device)

    outputs= model.generate(
        **inputs,
        max_new_tokens=512,
        temperature=0.7,
        top_p=0.8,
        top_k=20,
        do_samples=True
    )

    generated_tokens =outputs[
        0
    ][
        inputs["input_ids"].shape[-1]:
    ]

    answer= tokenizer.decode(
        generated_tokens,
        skip_special_tokens=True
    )

    return answer

