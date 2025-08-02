import streamlit as st
from create_node import create_node
from semantic_search import search_concepts
from cluster_nodes import assign_clusters
from visualize_graph import fetch_graph
import streamlit.components.v1 as components

# Streamlit page config
st.set_page_config(page_title="Knowledge Graph Builder", layout="wide")

# Title
st.title("🧠 SPACE AI Knowledge Graph Builder")

# --- Add Concept Section ---
st.header("➕ Add New Concept")
concept = st.text_input("Enter a new concept")
if st.button("Add Concept"):
    if concept:
        create_node(concept)

        # Import and run clustering & relationship logic
        from cluster_nodes import assign_clusters
        from create_relationships import create_relationships

        create_relationships()
        assign_clusters()

        st.success(f"✅ Concept added, clustered, and relationships updated: {concept}")
    else:
        st.warning("Please enter a concept.")



# --- Semantic Search Section ---
st.header("🔍 Semantic Search")
query = st.text_input("Enter a search query")
if st.button("Search"):
    if query.strip():
        results = search_concepts(query)
        if results:
            st.write("### 🔎 Similar Concepts:")
            for result in results:
                st.markdown(f"- {result}")
        else:
            st.info("No similar concepts found.")
    else:
        st.warning("⚠️ Please enter a search query.")

# --- Cluster Assignment ---
st.header("🧩 Cluster Concepts")
if st.button("Assign Clusters"):
    assign_clusters()
    st.success("✅ Clusters assigned successfully!")

# --- Graph Visualization ---
st.header("📈 Visualize Knowledge Graph")
if st.button("Visualize Graph"):
    net = fetch_graph()
    net.save_graph("graph.html")
    with open("graph.html", "r", encoding="utf-8") as f:
        html = f.read()
        components.html(html, height=600, scrolling=True)
