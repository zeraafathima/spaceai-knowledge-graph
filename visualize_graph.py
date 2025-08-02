from neo4j import GraphDatabase
from pyvis.network import Network

NEO4J_URI = "bolt://127.0.0.1:7687"
NEO4J_USERNAME = "neo4j"
NEO4J_PASSWORD = "Fathima@123"

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USERNAME, NEO4J_PASSWORD))

def fetch_graph():
    net = Network(height="600px", width="100%", bgcolor="#222222", font_color="white")

    # To avoid duplicate nodes
    added_nodes = set()

    with driver.session() as session:
        query = """
        MATCH (a:Concept)-[r:RELATED]->(b:Concept)
        RETURN a.text AS source, b.text AS target, r.score AS score, 
               coalesce(a.cluster, 0) AS clusterA, 
               coalesce(b.cluster, 0) AS clusterB
        """
        results = session.run(query)

        for record in results:
            source = record["source"]
            target = record["target"]
            score = record["score"]
            clusterA = record["clusterA"]
            clusterB = record["clusterB"]

            if source not in added_nodes:
                net.add_node(source, label=source, 
                             color=f"hsl({int(clusterA)*60 % 360}, 70%, 50%)")
                added_nodes.add(source)

            if target not in added_nodes:
                net.add_node(target, label=target, 
                             color=f"hsl({int(clusterB)*60 % 360}, 70%, 50%)")
                added_nodes.add(target)

            net.add_edge(source, target, value=score)

    return net
