import faiss
import numpy as np

def build_index(vectors):

    dimension = vectors.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(
        np.array(vectors).astype("float32")
    )

    return index


def search_chunks(
    index,
    query_vector,
    chunks,
    k=5
):

    distances, indices = index.search(
        np.array(query_vector).astype("float32"),
        k
    )

    results = []

    for idx in indices[0]:

        results.append(
            chunks[idx]
        )

    return results