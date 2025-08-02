import streamlit as st
from sentence_transformers import SentenceTransformer, util
from neo4j import GraphDatabase
import torch

# Neo4j Config
NEO4J_URI = "bolt://127.0.0.1:7687"
NEO4J_USERNAME = "neo4j"
NEO4J_PASSWORD = "Fathima@123"
driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USERNAME, NEO4J_PASSWORD))

# Load model
model = SentenceTransformer('all-MiniLM-L6-v2')

st.title("🧠 Knowledge Graph Builder")

# Function to add node
def add_concept(text):
    embedding = model.encode(text).tolist()
    with driver.session() as session:
        session.run("CREATE (n:Concept {text: $text, embedding: $embedding})",
                    text=text, embedding=embedding)

# Function to search
def search(query):
    query_embedding = model.encode(query, convert_to_tensor=True)
    with driver.session() as session:
        results = session.run("MATCH (n:Concept) RETURN n.text AS text, n.embedding AS embedding")
        texts = []
        scores = []
        for record in results:
            text = record["text"]
            emb = torch.tensor(record["embedding"])
            score = util.pytorch_cos_sim(query_embedding, emb).item()
            texts.append((text, score))
        return sorted(texts, key=lambda x: x[1], reverse=True)[:5]

# Input Section
concept = st.text_input("📥 Enter a concept to add:")
if st.button("Add Concept"):
    add_concept(concept)
    st.success(f"✅ Concept added: {concept}")

# Search Section
query = st.text_input("🔍 Enter a search query:")
if st.button("Search"):
    results = search(query)
    st.subheader("🔎 Top Results:")
    for text, score in results:
        st.write(f"**{text}** - Similarity Score: `{score:.2f}`")
