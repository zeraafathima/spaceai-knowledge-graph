from neo4j import GraphDatabase
from sentence_transformers import SentenceTransformer, util

NEO4J_URI = "bolt://127.0.0.1:7687"
NEO4J_USERNAME = "neo4j"
NEO4J_PASSWORD = "Fathima@123"

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USERNAME, NEO4J_PASSWORD))
model = SentenceTransformer('all-MiniLM-L6-v2')

def get_all_nodes(tx):
    query = "MATCH (n:Concept) RETURN n.text AS text"
    result = tx.run(query)
    return [record["text"] for record in result]

# ✅ This is what Streamlit will call
def search_concepts(query_text, top_k=3, threshold=0.4):
    with driver.session() as session:
        texts = session.execute_read(get_all_nodes)
        query_embedding = model.encode(query_text, convert_to_tensor=True)
        corpus_embeddings = model.encode(texts, convert_to_tensor=True)

        similarities = util.pytorch_cos_sim(query_embedding, corpus_embeddings)[0]
        results = []

        for idx, score in enumerate(similarities):
            if score >= threshold:
                results.append((texts[idx], round(score.item(), 3)))

        # Sort by score, descending
        results.sort(key=lambda x: x[1], reverse=True)

        return results[:top_k]  # return top K similar concepts

