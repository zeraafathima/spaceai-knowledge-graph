from neo4j import GraphDatabase
from pyvis.network import Network

NEO4J_URI = "bolt://127.0.0.1:7687"
NEO4J_USERNAME = "neo4j"
NEO4J_PASSWORD = "Fathima@123"

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USERNAME, NEO4J_PASSWORD))

def fetch_graph():
    net = Network(height="600px", width="100%", bgcolor="#222222", font_color="white")

    with driver.session() as session:
        query = """
        MATCH (n:Concept)
        OPTIONAL MATCH (n)-[r:RELATED]->(m:Concept)
        RETURN n.text AS source, m.text AS target, r.score AS score, n.cluster AS clusterA, m.cluster AS clusterB
        """

        results = session.run(query)

        added_nodes = set()

        for record in results:
            source = record["source"]
            target = record["target"]
            score = record["score"]
            clusterA = record.get("clusterA", 0)
            clusterB = record.get("clusterB", 0)

            # Add source node
            if source not in added_nodes:
                net.add_node(source, label=source, color=f"hsl({int(clusterA)*60 % 360}, 70%, 50%)")
                added_nodes.add(source)

            # Add target node only if exists
            if target and target not in added_nodes:
                net.add_node(target, label=target, color=f"hsl({int(clusterB)*60 % 360}, 70%, 50%)")
                added_nodes.add(target)

            # Add edge if relationship exists
            if target and score:
                net.add_edge(source, target, value=score)

    return net
