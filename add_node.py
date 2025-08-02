from neo4j import GraphDatabase
import numpy as np

NEO4J_URI = "bolt://127.0.0.1:7687"
NEO4J_USERNAME = "neo4j"
NEO4J_PASSWORD = "Fathima@123"

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USERNAME, NEO4J_PASSWORD))

def add_text_node(text, embedding):
    with driver.session() as session:
        session.run("""
            CREATE (t:Text {content: $text, embedding: $embedding})
        """, text=text, embedding=embedding)

if __name__ == "__main__":
    # Dummy test input
    text = "SPACEAI is the future of AI"
    embedding = [-0.0540, -0.0343, -0.0245, -0.0116, -0.0208]  # use full embedding here

    add_text_node(text, embedding)
    print("✅ Node added to Neo4j!")
