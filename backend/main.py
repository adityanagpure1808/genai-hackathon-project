# from fastapi import FastAPI, UploadFile
# import shutil

# from services.ocr_service import extract_text_from_pdf

# app = FastAPI()


# @app.post("/upload")
# async def upload_pdf(file: UploadFile):

#     file_path = f"data/{file.filename}"

#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     pages = extract_text_from_pdf(file_path)

#     return {
#         "message": "PDF processed successfully",
#         "pages": pages
#     }







# from fastapi import FastAPI, UploadFile
# import shutil
# import os

# from services.ocr_service import extract_text_from_pdf
# from services.chunk_service import chunk_pages
# from services.rag_service import build_index, retrieve
# from models.schemas import QuestionRequest

# app = FastAPI()

# DATA_FOLDER = "data"

# os.makedirs(DATA_FOLDER, exist_ok=True)


# @app.post("/upload")

# async def upload_pdf(file: UploadFile):

#     file_path = f"{DATA_FOLDER}/{file.filename}"

#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     pages = extract_text_from_pdf(file_path)

#     chunks = chunk_pages(pages)

#     build_index(chunks)

#     return {
#         "message": "PDF processed successfully",
#         "pages": len(pages),
#         "chunks": len(chunks)
#     }


# @app.post("/ask")

# def ask_question(request: QuestionRequest):

#     results = retrieve(request.question)

#     return {
#         "question": request.question,
#         "results": results
#     }







# from fastapi import FastAPI, UploadFile
# import shutil
# import os

# from services.ocr_service import extract_text_from_pdf
# from services.chunk_service import chunk_pages
# from services.rag_service import build_index, answer_question
# from models.schemas import QuestionRequest

# app = FastAPI()

# DATA_FOLDER = "data"

# os.makedirs(DATA_FOLDER, exist_ok=True)


# @app.post("/upload")
# async def upload_pdf(file: UploadFile):

#     file_path = f"{DATA_FOLDER}/{file.filename}"

#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     pages = extract_text_from_pdf(file_path)

#     chunks = chunk_pages(pages)

#     build_index(chunks)

#     return {
#         "message": "PDF processed successfully",
#         "pages": len(pages),
#         "chunks": len(chunks)
#     }


# @app.post("/ask")
# def ask_question(request: QuestionRequest):

#     answer, pages = answer_question(request.question)

#     return {
#         "question": request.question,
#         "answer": answer,
#         "sources": pages
#     }

# working






# from fastapi import FastAPI, UploadFile
# import shutil
# import os
# import uuid

# from services.ocr_service import extract_text_from_pdf
# from services.chunk_service import chunk_pages
# from services.rag_service import build_index, answer_question
# from models.schemas import QuestionRequest

# app = FastAPI()

# DATA_FOLDER = "data"

# os.makedirs(DATA_FOLDER, exist_ok=True)


# @app.post("/upload")
# async def upload_pdf(file: UploadFile):

#     document_id = str(uuid.uuid4())

#     file_path = f"{DATA_FOLDER}/{file.filename}"

#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     pages = extract_text_from_pdf(file_path)

#     chunks = chunk_pages(pages, document_id)

#     build_index(chunks)

#     return {
#         "message": "PDF processed successfully",
#         "document_id": document_id,
#         "pages": len(pages),
#         "chunks": len(chunks)
#     }


# @app.post("/ask")
# def ask_question(request: QuestionRequest):

#     answer, pages = answer_question(request.question)

#     return {
#         "question": request.question,
#         "answer": answer,
#         "sources": pages
#     }
## working

# from fastapi import FastAPI, UploadFile
# import shutil
# import os
# import uuid

# from services.ocr_service import extract_text_from_pdf
# from services.chunk_service import chunk_pages
# from services.rag_service import build_index, answer_question
# from models.schemas import QuestionRequest

# app = FastAPI()

# DATA_FOLDER = "data"

# os.makedirs(DATA_FOLDER, exist_ok=True)

# # Conversation memory
# chat_history = []


# @app.post("/upload")
# async def upload_pdf(file: UploadFile):

#     document_id = str(uuid.uuid4())

#     file_path = f"{DATA_FOLDER}/{file.filename}"

#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     pages = extract_text_from_pdf(file_path)

#     chunks = chunk_pages(pages, document_id)

#     build_index(chunks)

#     return {
#         "message": "PDF processed successfully",
#         "document_id": document_id,
#         "pages": len(pages),
#         "chunks": len(chunks)
#     }


# @app.post("/ask")
# def ask_question(request: QuestionRequest):

#     answer, sources = answer_question(request.question)

#     chat_history.append({
#         "question": request.question,
#         "answer": answer
#     })

#     return {
#         "answer": answer,
#         "sources": sources,
#         "history": chat_history[-3:]
#     }

# # working

# from fastapi import FastAPI, UploadFile
# import shutil
# import os
# import uuid

# from services.ocr_service import extract_text_from_pdf
# from services.chunk_service import chunk_pages
# from services.rag_service import build_index, answer_question
# from models.schemas import QuestionRequest

# app = FastAPI()

# DATA_FOLDER = "data"

# os.makedirs(DATA_FOLDER, exist_ok=True)

# # Conversation memory
# chat_history = []


# @app.post("/upload")
# async def upload_pdf(file: UploadFile):

#     document_id = str(uuid.uuid4())

#     file_path = f"{DATA_FOLDER}/{file.filename}"

#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     pages = extract_text_from_pdf(file_path)

#     chunks = chunk_pages(pages, document_id)

#     build_index(chunks)

#     return {
#         "message": "PDF processed successfully",
#         "document_id": document_id,
#         "pages": len(pages),
#         "chunks": len(chunks)
#     }


# @app.post("/ask")
# def ask_question(request: QuestionRequest):

#     answer, sources, confidence = answer_question(request.question)

#     chat_history.append({
#         "question": request.question,
#         "answer": answer
#     })

#     return {
#         "question": request.question,
#         "answer": answer,
#         "sources": sources,
#         "confidence": confidence,
#         "history": chat_history[-3:]
#     }


# # working

# from fastapi import FastAPI, UploadFile
# import shutil
# import os
# import uuid

# from services.ocr_service import extract_text_from_pdf
# from services.chunk_service import chunk_pages
# from services.rag_service import build_index, answer_question
# from models.schemas import QuestionRequest

# app = FastAPI()

# DATA_FOLDER = "data"

# os.makedirs(DATA_FOLDER, exist_ok=True)

# # Conversation memory
# chat_history = []


# @app.post("/upload")
# async def upload_pdf(file: UploadFile):

#     document_id = str(uuid.uuid4())

#     file_path = f"{DATA_FOLDER}/{file.filename}"

#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     pages = extract_text_from_pdf(file_path)

#     chunks = chunk_pages(pages, document_id)

#     build_index(chunks)

#     return {
#         "message": "PDF processed successfully",
#         "document_id": document_id,
#         "pages": len(pages),
#         "chunks": len(chunks)
#     }


# @app.post("/ask")
# def ask_question(request: QuestionRequest):

#     answer, sources, confidence = answer_question(request.question)

#     chat_history.append({
#         "question": request.question,
#         "answer": answer,
#         "confidence": confidence
#     })

#     return {
#         "question": request.question,
#         "answer": answer,
#         "sources": sources,
#         "confidence": confidence,
#         "history": chat_history[-3:]
#     }








# from fastapi import FastAPI, UploadFile
# import shutil
# import os
# import uuid

# from services.ocr_service import extract_text_from_pdf
# from services.chunk_service import chunk_pages
# from services.rag_service import build_index, answer_question
# from models.schemas import QuestionRequest

# app = FastAPI()

# DATA_FOLDER = "data"

# os.makedirs(DATA_FOLDER, exist_ok=True)

# # Conversation memory
# chat_history = []


# @app.post("/upload")
# async def upload_pdf(file: UploadFile):

#     # Generate unique document ID
#     document_id = str(uuid.uuid4())

#     file_path = f"{DATA_FOLDER}/{file.filename}"

#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     pages = extract_text_from_pdf(file_path)

#     # Add document_id to each chunk
#     chunks = chunk_pages(pages, document_id)

#     # Add embeddings to FAISS index
#     build_index(chunks)

#     return {
#         "message": "PDF processed successfully",
#         "document_id": document_id,
#         "pages": len(pages),
#         "chunks": len(chunks)
#     }


# @app.post("/ask")
# def ask_question(request: QuestionRequest):

#     answer, sources, confidence = answer_question(request.question)

#     chat_history.append({
#         "question": request.question,
#         "answer": answer,
#         "confidence": confidence
#     })

#     return {
#         "question": request.question,
#         "answer": answer,
#         "sources": sources,
#         "confidence": confidence,
#         "history": chat_history[-3:]
#     }
## recently edited

# from fastapi import FastAPI, UploadFile
# import shutil
# import os
# import uuid

# from services.ocr_service import extract_text_from_pdf
# from services.chunk_service import chunk_pages
# from services.rag_service import build_index, answer_question
# from services.vector_store import metadata
# from services.llm_service import generate_answer
# from models.schemas import QuestionRequest

# app = FastAPI()

# DATA_FOLDER = "data"

# os.makedirs(DATA_FOLDER, exist_ok=True)

# # Conversation memory
# chat_history = []


# @app.post("/upload")
# async def upload_pdf(file: UploadFile):

#     # Generate unique document ID
#     document_id = str(uuid.uuid4())

#     file_path = f"{DATA_FOLDER}/{file.filename}"

#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     pages = extract_text_from_pdf(file_path)

#     # Add document_id to chunks
#     chunks = chunk_pages(pages, document_id)

#     # Add embeddings to FAISS index
#     build_index(chunks)

#     return {
#         "message": "PDF processed successfully",
#         "document_id": document_id,
#         "pages": len(pages),
#         "chunks": len(chunks)
#     }


# @app.post("/ask")
# def ask_question(request: QuestionRequest):

#     answer, sources, confidence = answer_question(request.question)

#     chat_history.append({
#         "question": request.question,
#         "answer": answer,
#         "confidence": confidence
#     })

#     return {
#         "question": request.question,
#         "answer": answer,
#         "sources": sources,
#         "confidence": confidence
#     }


# @app.get("/summarize/{document_id}")
# def summarize_document(document_id: str):

#     text = ""

#     for chunk in metadata:
#         if chunk["document"] == document_id:
#             text += chunk["text"] + "\n"

#     summary = generate_answer("Summarize this document", text)

#     return {
#         "document_id": document_id,
#         "summary": summary
#     }


from fastapi import FastAPI, UploadFile
import shutil
import os
import uuid

from services.ocr_service import extract_text_from_pdf
from services.chunk_service import chunk_pages
from services.rag_service import build_index, answer_question
from services.vector_store import metadata
from services.llm_service import generate_answer
from models.schemas import QuestionRequest
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_FOLDER = "data"

os.makedirs(DATA_FOLDER, exist_ok=True)

# Conversation memory
chat_history = []


@app.post("/upload")
async def upload_pdf(file: UploadFile):

    # Generate unique document ID
    document_id = str(uuid.uuid4())

    file_path = f"{DATA_FOLDER}/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    pages = extract_text_from_pdf(file_path)

    # Split pages into chunks with document ID
    chunks = chunk_pages(pages, document_id)

    # Add embeddings to FAISS index
    build_index(chunks)

    return {
        "message": "PDF processed successfully",
        "document_id": document_id,
        "pages": len(pages),
        "chunks": len(chunks)
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):

    answer, sources, confidence = answer_question(request.question)

    # Save conversation
    chat_history.append({
        "question": request.question,
        "answer": answer,
        "confidence": confidence
    })

    return {
        "question": request.question,
        "answer": answer,
        "sources": sources,
        "confidence": confidence,
        "history": chat_history[-3:]   # last 3 interactions
    }


@app.get("/summarize/{document_id}")
def summarize_document(document_id: str):

    text = ""

    for chunk in metadata:
        if chunk["document"] == document_id:
            text += chunk["text"] + "\n"

    summary = generate_answer("Summarize this document", text)

    return {
        "document_id": document_id,
        "summary": summary
    }