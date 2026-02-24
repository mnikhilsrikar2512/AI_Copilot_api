from mlx_lm import load, generate
from .core.config import MODEL_NAME, MAX_TOKENS

# Load model once
model, tokenizer = load(MODEL_NAME)

def detect_mode(text):
    word_count = len(text.split())
    if word_count < 8:
        return "draft"
    if "explain" in text.lower():
        return "explain"
    if "rewrite" in text.lower():
        return "rewrite"
    return "enhance"

def build_prompt(text, target_words=None):
    mode = detect_mode(text)
    
    if mode == "draft":
        instruction = "Generate complete content from this idea."
    elif mode == "explain":
        instruction = "Provide a clear, structured explanation."
    elif mode == "rewrite":
        instruction = "Rewrite and improve professionally."
    else:
        instruction = "Improve clarity, structure, grammar, and expand intelligently."

    length_instruction = (
        f"Aim for approximately {target_words} words."
        if target_words
        else "Length should feel natural and appropriate."
    )

    # Simplified prompt to avoid Phi-3 repeating instructions
    prompt = f"<|user|>\n{instruction} {length_instruction}\nInput: {text}<|end|>\n<|assistant|>\n"
    return prompt

def generate_content(text, target_words=None):
    prompt = build_prompt(text, target_words)
    
    # We pass temperature directly. If your version still errors, 
    # remove temp and top_p entirely as a fallback.
    try:
        response = generate(
            model,
            tokenizer,
            prompt=prompt,
            max_tokens=MAX_TOKENS,
            temp=0.7,
            top_p=0.9
        )
    except TypeError:
        # Fallback for older versions that don't accept these keywords in generate()
        response = generate(
            model,
            tokenizer,
            prompt=prompt,
            max_tokens=MAX_TOKENS
        )
    
    return response.strip()