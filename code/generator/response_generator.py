
from generator.prompt_builder import build_prompt

def generate_answer(query, docs):
    context = "\n".join(docs)

    prompt = build_prompt(query, context)

    return f"Generated Answer based on context:\n\n{prompt}"
