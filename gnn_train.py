# GNN scaffold: if PyG available use it, otherwise use NetworkX + PyTorch stub
try:
    import torch
    from torch_geometric.data import Data
    from torch_geometric.nn import GCNConv
    PYG = True
except Exception:
    PYG = False

import networkx as nx
import torch

def train_stub():
    print('Training fallback GNN stub with NetworkX')
    G = nx.karate_club_graph()
    # create simple node embeddings and a toy classifier
    X = torch.randn((G.number_of_nodes(), 16))
    labels = torch.randint(0, 2, (G.number_of_nodes(),))
    # minimal training loop
    for epoch in range(5):
        loss = ((X - X.mean(0))**2).mean()
        print('epoch', epoch, 'loss', loss.item())

if __name__ == '__main__':
    if PYG:
        print('Use PyG training (implement as needed)')
    else:
        train_stub()
