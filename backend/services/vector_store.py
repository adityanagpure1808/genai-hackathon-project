# import faiss
# import numpy as np

# index = None
# metadata = []


# def create_index(vectors, chunks):

#     global index, metadata

#     dimension = len(vectors[0])

#     index = faiss.IndexFlatL2(dimension)

#     index.add(np.array(vectors))

#     metadata = chunks


# def search(query_vector, k=5):

#     global index

#     distances, indices = index.search(query_vector, k)

#     results = []

#     for idx in indices[0]:

#         if idx < len(metadata):

#             results.append(metadata[idx])

#     return results

# # working


# import faiss
# import numpy as np

# index = None
# metadata = []


# def create_index(vectors, chunks):

#     global index, metadata

#     dimension = len(vectors[0])

#     index = faiss.IndexFlatL2(dimension)

#     index.add(np.array(vectors))

#     metadata = chunks


# def search(query_vector, k=5):

#     global index

#     distances, indices = index.search(query_vector, k)

#     results = []

#     for i, idx in enumerate(indices[0]):

#         if idx < len(metadata):

#             distance = distances[0][i]

#             confidence = round(1 / (1 + distance), 2)

#             result = metadata[idx].copy()
#             result["confidence"] = confidence

#             results.append(result)

#     return results
# # working

# import faiss
# import numpy as np

# index = None
# metadata = []


# def create_index(vectors, chunks):

#     global index, metadata

#     dimension = len(vectors[0])

#     index = faiss.IndexFlatL2(dimension)

#     index.add(np.array(vectors))

#     metadata = chunks


# def search(query_vector, k=5):

#     global index

#     distances, indices = index.search(query_vector, k)

#     results = []

#     for dist, idx in zip(distances[0], indices[0]):

#         if idx < len(metadata):

#             confidence = round(1 / (1 + dist), 2)

#             results.append({
#                 "text": metadata[idx]["text"],
#                 "page": metadata[idx]["page"],
#                 "document": metadata[idx]["document"],
#                 "distance": float(dist),
#                 "confidence": confidence
#             })

#     return results







import faiss
import numpy as np

index = None
metadata = []


def create_index(vectors, chunks):

    global index, metadata

    vectors = np.array(vectors).astype("float32")

    if index is None:
        dimension = vectors.shape[1]
        index = faiss.IndexFlatL2(dimension)

    # Add new vectors to existing index
    index.add(vectors)

    # Keep metadata for all documents
    metadata.extend(chunks)


def search(query_vector, k=5):

    global index, metadata

    query_vector = np.array(query_vector).astype("float32")

    distances, indices = index.search(query_vector, k)

    results = []

    for dist, idx in zip(distances[0], indices[0]):

        if idx < len(metadata):

            item = metadata[idx]

            confidence = round(1 / (1 + dist), 2)

            results.append({
                "text": item["text"],
                "page": item["page"],
                "document": item["document"],
                "distance": float(dist),
                "confidence": confidence
            })

    return results