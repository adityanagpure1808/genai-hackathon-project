# from config import CHUNK_SIZE

# def chunk_pages(pages):

#     chunks = []

#     for page in pages:

#         words = page["text"].split()

#         for i in range(0, len(words), CHUNK_SIZE):

#             chunk = " ".join(words[i:i+CHUNK_SIZE])

#             chunks.append({
#                 "text": chunk,
#                 "page": page["page"]
#             })

#     return chunks

# working







# from config import CHUNK_SIZE


# def chunk_pages(pages, document_id):

#     chunks = []

#     for page in pages:

#         words = page["text"].split()

#         for i in range(0, len(words), CHUNK_SIZE):

#             chunk = " ".join(words[i:i + CHUNK_SIZE])

#             chunks.append({
#                 "text": chunk,
#                 "page": page["page"],
#                 "document": document_id
#             })

#     return chunks




from config import CHUNK_SIZE


def chunk_pages(pages, document_id):

    chunks = []

    for page in pages:

        words = page["text"].split()

        for i in range(0, len(words), CHUNK_SIZE):

            chunk = " ".join(words[i:i + CHUNK_SIZE])

            chunks.append({
                "text": chunk,
                "page": page["page"],
                "document": document_id
            })

    return chunks