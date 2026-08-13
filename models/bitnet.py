from llama_cpp import llama_cpp

MODEL_REPO = "microsoft/bitnet-b1.58-2B-4T-gguf"
MODEL_FILE = "ggml-model-i2_s.gguf"

llm = Llama.from_pretrained(
    repo_id=MODEL_REPO,
    filename= MODEL_FILE,
    n_ctx = 4096,
    verbose= False
)

def ask_bitnet(prompt: str) -> str:
    reponse = llm.create_chat_completion(
        messages = [
            {
                "role":"user",
                "content": prompt,
            }
        ],
        temperature = 0.2,
        max_tokens = 512,
    )

    answer = reponse["choices"][0]["message"]["content"]

    return answer
    
