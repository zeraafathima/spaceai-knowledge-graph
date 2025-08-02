from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")  # Free, fast, powerful

def get_embedding(text):
    return model.encode(text).tolist()

if __name__ == "__main__":
    input_text = input("Enter a short text: ")
    embedding = get_embedding(input_text)
    print("\n🔢 Embedding Vector:")
    print(embedding[:10], "...")
