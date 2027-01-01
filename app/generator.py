from threading import Lock

from mlx_lm import load, generate
from mlx_lm.sample_utils import make_sampler
from .core.config import MODEL_NAME, MAX_TOKENS, TEMPERATURE, TOP_P

_lock = Lock()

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

def build_prompt(text, target_words=None, mode=None, tone=None):
    mode = mode or detect_mode(text)

    if mode == "draft":
        instruction = "Generate complete content from this idea."
    elif mode == "explain":
        instruction = "Provide a clear, structured explanation."
    elif mode == "rewrite":
        instruction = "Rewrite and improve professionally." if not tone else "Rewrite and improve."
    elif mode == "shorten":
        instruction = "Make this shorter and keep every important fact."
    elif mode == "proofread":
        instruction = "Correct only spelling, grammar and punctuation. Reply with the corrected text only."
    else:
        instruction = "Improve clarity, structure, grammar, and expand intelligently."

    length_instruction = (
        f"Aim for approximately {target_words} words."
        if target_words
        else "Length should feel natural and appropriate."
    )
    if mode == "proofread":
        length_instruction = ""
    elif tone:
        instruction += f" Use a {tone} tone."

    # Simplified prompt to avoid Phi-3 repeating instructions
    prompt = f"<|user|>\n{instruction} {length_instruction}\nInput: {text}<|end|>\n<|assistant|>\n"
    return prompt

def generate_content(text, target_words=None, mode=None, tone=None):
    prompt = build_prompt(text, target_words, mode, tone)

    # The model is shared, so generate one text at a time and let later requests wait
    with _lock:
        response = generate(
            model,
            tokenizer,
            prompt=prompt,
            max_tokens=MAX_TOKENS,
            sampler=make_sampler(temp=TEMPERATURE, top_p=TOP_P),
        )

    return response.strip()
