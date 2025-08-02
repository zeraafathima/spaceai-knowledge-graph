from neo4j import GraphDatabase
from sentence_transformers import SentenceTransformer
from sklearn.cluster import KMeans
import numpy as np

NEO4J_URI = "bolt://127.0.0.1:7687"
NEO4J_USERNAME = "neo4j"
NEO4J_PASSWORD = "Fathima@123"

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USERNAME, NEO4J_PASSWORD))
model = SentenceTransformer('all-MiniLM-L6-v2')

def get_nodes_and_embeddings(tx):
    result = tx.run("MATCH (n:Concept) RETURN n.text AS text")
    texts = []
    for record in result:
        texts.append(record["text"])
    embeddings = model.encode(texts)
    return texts, embeddings

def assign_clusters():
    with driver.session() as session:
        texts, embeddings = session.execute_read(get_nodes_and_embeddings)

        # Cluster embeddings
        k = 3  # or dynamically determine based on len(texts)
        kmeans = KMeans(n_clusters=k, random_state=42)
        labels = kmeans.fit_predict(embeddings)

        for text, cluster_id in zip(texts, labels):
            session.run(
                """
                MATCH (n:Concept {text: $text})
                SET n.cluster = $cluster
                """,
                text=text,
                cluster=int(cluster_id)
            )

        print("✅ Cluster labels assigned to nodes!")

if __name__ == "__main__":
    assign_clusters()
