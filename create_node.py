from neo4j import GraphDatabase
from sentence_transformers import SentenceTransformer

# Neo4j connection config
NEO4J_URI = "bolt://127.0.0.1:7687"
NEO4J_USERNAME = "neo4j"
NEO4J_PASSWORD = "Fathima@123"

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USERNAME, NEO4J_PASSWORD))
model = SentenceTransformer('all-MiniLM-L6-v2')

def create_node(text):
    embedding = model.encode(text).tolist()
    
    with driver.session() as session:
        session.run(
            """
            MERGE (n:Concept {text: $text})
            SET n.embedding = $embedding
            """,
            text=text,
            embedding=embedding
        )
    print(f"✅ Node created for: {text}")

if __name__ == "__main__":
    input_text = input("Enter a concept to add: ")
    create_node(input_text)
