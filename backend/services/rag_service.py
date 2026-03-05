# from services.embedding_service import embed_texts, embed_query
# from services.vector_store import create_index, search
# from config import TOP_K


# def build_index(chunks):

#     texts = [c["text"] for c in chunks]

#     vectors = embed_texts(texts)

#     create_index(vectors, chunks)


# def retrieve(question):

#     query_vector = embed_query(question)

#     results = search(query_vector, TOP_K)

#     return results








# from services.embedding_service import embed_texts, embed_query
# from services.vector_store import create_index, search
# from services.llm_service import generate_answer
# from config import TOP_K


# def build_index(chunks):
#     """
#     Create vector index from document chunks
#     """

#     texts = [c["text"] for c in chunks]

#     vectors = embed_texts(texts)

#     create_index(vectors, chunks)


# def retrieve(question):
#     """
#     Retrieve relevant chunks for a question
#     """

#     query_vector = embed_query(question)

#     results = search(query_vector, TOP_K)

#     return results


# def answer_question(question):
#     """
#     Generate answer using retrieved context
#     """

#     results = retrieve(question)

#     context = ""
#     pages = []

#     for r in results:
#         context += r["text"] + "\n"
#         pages.append(r["page"])

#     answer = generate_answer(question, context)

#     return answer, list(set(pages))
# working



# from services.embedding_service import embed_texts, embed_query
# from services.vector_store import create_index, search
# from services.llm_service import generate_answer
# from config import TOP_K


# def build_index(chunks):
#     """
#     Create vector index from document chunks
#     """

#     texts = [c["text"] for c in chunks]

#     vectors = embed_texts(texts)

#     create_index(vectors, chunks)


# def retrieve(question):
#     """
#     Retrieve relevant chunks for a question
#     """

#     query_vector = embed_query(question)

#     results = search(query_vector, TOP_K)

#     return results


# def answer_question(question):
#     """
#     Generate answer using retrieved context
#     """

#     results = retrieve(question)

#     context = ""
#     sources = []

#     for r in results:
#         context += r["text"] + "\n"
#         sources.append({
#             "page": r["page"],
#             "document": r["document"]
#         })

#     answer = generate_answer(question, context)

#     return answer, sources
# # working


# from services.embedding_service import embed_texts, embed_query
# from services.vector_store import create_index, search
# from services.llm_service import generate_answer
# from config import TOP_K


# def build_index(chunks):
#     """
#     Create vector index from document chunks
#     """

#     texts = [c["text"] for c in chunks]

#     vectors = embed_texts(texts)

#     create_index(vectors, chunks)


# def retrieve(question):
#     """
#     Retrieve relevant chunks for a question
#     """

#     query_vector = embed_query(question)

#     results = search(query_vector, TOP_K)

#     return results


# def answer_question(question):
#     """
#     Generate answer using retrieved context
#     """

#     results = retrieve(question)

#     context = ""
#     sources = []
#     confidences = []

#     for r in results:

#         context += r["text"] + "\n"

#         sources.append({
#             "page": r["page"],
#             "document": r["document"]
#         })

#         # Convert FAISS distance to confidence score
#         confidence = round(1 / (1 + r["distance"]), 2)

#         confidences.append(confidence)

#     answer = generate_answer(question, context)

#     overall_confidence = max(confidences) if confidences else 0

#     return answer, sources, overall_confidence
## working

# from services.embedding_service import embed_texts, embed_query
# from services.vector_store import create_index, search
# from services.llm_service import generate_answer
# from config import TOP_K


# def build_index(chunks):
#     """
#     Create vector index from document chunks
#     """

#     texts = [c["text"] for c in chunks]

#     vectors = embed_texts(texts)

#     create_index(vectors, chunks)


# def retrieve(question):
#     """
#     Retrieve relevant chunks for a question
#     """

#     query_vector = embed_query(question)

#     results = search(query_vector, TOP_K)

#     return results


# def answer_question(question):
#     """
#     Generate answer using retrieved context
#     """

#     results = retrieve(question)

#     context = ""
#     sources = []
#     confidences = []

#     for r in results:

#         context += r["text"] + "\n"

#         sources.append({
#             "page": r["page"],
#             "document": r["document"]
#         })

#         # Convert FAISS distance to confidence score
#         confidence = round(1 / (1 + r["distance"]), 2)

#         confidences.append(confidence)

#     answer = generate_answer(question, context)

#     overall_confidence = max(confidences) if confidences else 0

#     return answer, sources, overall_confidence









from services.embedding_service import embed_texts, embed_query
from services.vector_store import create_index, search
from services.llm_service import generate_answer
from config import TOP_K


def build_index(chunks):
    """
    Create vector index from document chunks
    """

    texts = [c["text"] for c in chunks]

    vectors = embed_texts(texts)

    create_index(vectors, chunks)


def retrieve(question):
    """
    Retrieve relevant chunks for a question
    """

    query_vector = embed_query(question)

    results = search(query_vector, TOP_K)

    return results


def answer_question(question):
    """
    Generate answer using retrieved context
    """

    results = retrieve(question)

    context = ""
    sources = []
    confidences = []

    for r in results:

        context += r["text"] + "\n"

        sources.append({
            "document": r["document"],
            "page": r["page"]
        })

        # Convert FAISS distance to confidence score
        confidence = round(1 / (1 + r["distance"]), 2)

        confidences.append(confidence)

    answer = generate_answer(question, context)

    overall_confidence = max(confidences) if confidences else 0

    return answer, sources, overall_confidence