#from utils.pdf_loader import load_pdf

#text = load_pdf("pdfs/sample.pdf")

#print(text[:1000])




'''from utils.pdf_loader import load_pdf
from utils.chunker import split_text

text = load_pdf("pdfs/sample.pdf")

chunks = split_text(text)

print("Total Chunks:", len(chunks))

print("\nFirst Chunk:\n")

print(chunks[0])'''


'''from utils.pdf_loader import load_pdf
from utils.chunker import split_text
from utils.embeddings import create_embeddings

text = load_pdf("pdfs/sample.pdf")

chunks = split_text(text)

vectors = create_embeddings(chunks)

print("Total Chunks:", len(chunks))

print("Embedding Shape:")

print(vectors.shape)

print("\nFirst Vector:\n")

print(vectors[0])'''


'''from utils.pdf_loader import load_pdf
from utils.chunker import split_text
from utils.embeddings import create_embeddings
from utils.vector_store import build_index

text = load_pdf("pdfs/sample.pdf")

chunks = split_text(text)

vectors = create_embeddings(chunks)

index = build_index(vectors)

print("Total Chunks:", len(chunks))
print("Embedding Shape:", vectors.shape)

print("\nFAISS Index Built Successfully!")
print("Total Vectors Stored:", index.ntotal)'''



'''from utils.pdf_loader import load_pdf
from utils.chunker import split_text
from utils.embeddings import create_embeddings
from utils.vector_store import build_index, search_chunks

text = load_pdf("pdfs/sample.pdf")

chunks = split_text(text)

vectors = create_embeddings(chunks)

index = build_index(vectors)

question = "What programming languages does Sai know?"

question_vector = create_embeddings(
    [question]
)

results = search_chunks(
    index,
    question_vector,
    chunks
)

print("\nQUESTION:\n")
print(question)

print("\nTOP MATCHING CHUNKS:\n")

for i, chunk in enumerate(results, 1):
    print(f"\nChunk {i}:\n")
    print(chunk)'''




from utils.pdf_loader import load_pdf
from utils.chunker import split_text
from utils.embeddings import create_embeddings
from utils.vector_store import build_index, search_chunks
from utils.llm import generate_answer

# Load PDF
text = load_pdf("pdfs/sample.pdf")

# Create chunks
chunks = split_text(text)

# Create embeddings
vectors = create_embeddings(chunks)

# Build FAISS index
index = build_index(vectors)

# Ask question
question = input("Ask a question: ")

# Convert question to embedding
question_vector = create_embeddings([question])

# Retrieve relevant chunks
results = search_chunks(
    index,
    question_vector,
    chunks,
    k=3
)

# Build context
context = "\n".join(results)

# Generate answer
answer = generate_answer(
    context,
    question
)

print("\nAnswer:\n")
print(answer)