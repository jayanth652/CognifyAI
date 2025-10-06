Neo4j local quickstart:
1. Run via docker: `docker run --name cognify-neo4j -p7474:7474 -p7687:7687 -d neo4j:5.10`
2. Default credentials set in `docker-compose.yml` for dev
3. Use `py2neo` or `neo4j` driver to push nodes/relationships

Example code snippet:

```python
from py2neo import Graph, Node, Relationship
graph = Graph('bolt://localhost:7687', auth=('neo4j', 'test'))

n1 = Node('Entity', name='OpenAI', type='ORG')
graph.create(n1)

n2 = Node('Entity', name='GPT-4', type='PRODUCT')
rel = Relationship(n1, 'LAUNCHED', n2)
graph.create(rel)
```
