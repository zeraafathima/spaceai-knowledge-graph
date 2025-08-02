from neo4j import GraphDatabase
from sentence_transformers import SentenceTransformer, util
import torch

NEO4J_URI = "bolt://127.0.0.1:7687"
NEO4J_USERNAME = "neo4j"
NEO4J_PASSWORD = "Fathima@123"  

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USERNAME, NEO4J_PASSWORD))

model = SentenceTransformer('all-MiniLM-L6-v2')

# Function to retrieve all concept texts
def get_all_nodes(tx):
    query = "MATCH (n:Concept) RETURN n.text AS text"
    result = tx.run(query)
    return [record["text"] for record in result]

# Function to create similarity-based relationships
def create_relationships():
    with driver.session() as session:
        # Use the updated method name: execute_read (was read_transaction)
        texts = session.execute_read(get_all_nodes)
        embeddings = model.encode(texts, convert_to_tensor=True)

        for i in range(len(texts)):
            for j in range(i + 1, len(texts)):
                score = util.pytorch_cos_sim(embeddings[i], embeddings[j]).item()

                if texts[i] != texts[j] and score > 0.3:  # Lowered threshold for testing
                    print(f"🔗 Linking: '{texts[i]}' → '{texts[j]}' | score: {score:.2f}")

                    session.run(
                        """
                        MATCH (a:Concept {text: $text1}), (b:Concept {text: $text2})
                        MERGE (a)-[:RELATED {score: $score}]->(b)
                        """,
                        text1=texts[i],
                        text2=texts[j],
                        score=score
                    )

        print("✅ Similarity-based relationships created!")

# Entry point
if __name__ == "__main__":
    create_relationships()
