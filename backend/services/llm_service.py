# import ollama


# def generate_answer(question, context):

#     prompt = f"""
# You are a study assistant.

# Answer ONLY using the notes provided.

# If the answer is not in the notes say:
# "I don't have enough information in the notes."

# Notes:
# {context}

# Question:
# {question}
# """

#     response = ollama.chat(
#         model="mistral",
#         messages=[{"role": "user", "content": prompt}]
#     )

#     return response["message"]["content"]
# # working







import ollama


def generate_answer(question, context):

    prompt = f"""
You are a study assistant.

Answer ONLY using the notes below.

If the answer is not present, respond exactly with:

"I don't have enough information in the notes."

Notes:
{context}

Question:
{question}
"""

    response = ollama.chat(
        model="mistral",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]