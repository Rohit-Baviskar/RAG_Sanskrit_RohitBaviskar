
def build_prompt(query, context):
    return f'''
You are a Sanskrit AI assistant.

Context:
{context}

Question:
{query}

Answer clearly with citations.
'''
