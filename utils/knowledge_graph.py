import json
from groq import Groq
import networkx as nx
from pyvis.network import Network
import os
from dotenv import load_dotenv

# load environment variables
load_dotenv()

# get API key
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_graph(transcript):

    prompt = f"""
Extract key concepts and relationships from this transcript.

Return output strictly in JSON format:

[
{{"source": "Concept1", "relation": "connects_to", "target": "Concept2"}},
{{"source": "Concept2", "relation": "depends_on", "target": "Concept3"}}
]

Transcript:
{transcript}
"""

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    response = completion.choices[0].message.content

    try:
        graph_data = json.loads(response)
    except:
        graph_data = []

    return graph_data


def create_graph_visual(graph_data):

    G = nx.DiGraph()

    for relation in graph_data:
        source = relation.get("source")
        target = relation.get("target")
        label = relation.get("relation")

        if source and target:
            G.add_edge(source, target, label=label)

    net = Network(height="600px", width="100%", directed=True)

    for node in G.nodes():
        net.add_node(node, label=node)

    for edge in G.edges(data=True):
        net.add_edge(edge[0], edge[1], title=edge[2]["label"])

    # ensure folder exists
    os.makedirs("data/graphs", exist_ok=True)

    net.save_graph("data/graphs/knowledge_graph.html")

    return "data/graphs/knowledge_graph.html"