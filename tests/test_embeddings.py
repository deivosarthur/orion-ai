from src.embeddings.embedding_generator import obtener_embeddings

embeddings = obtener_embeddings()

vector = embeddings.embed_query(
    "¿Cuántos días de vacaciones tengo?"
)

print(f"Dimensión del vector: {len(vector)}")

print("\nPrimeros 10 valores:\n")

print(vector[:10])