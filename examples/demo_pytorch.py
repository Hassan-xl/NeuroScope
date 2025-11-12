import sys
import os
import torch
import torch.nn as nn

# 🔧 Add project root to Python path so it finds neuroscope package
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from neuroscope import visualize

# 🚀 Example model: 3 inputs → 5 hidden → 2 output
class TinyNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(3, 5)
        self.fc2 = nn.Linear(5, 2)

    def forward(self, x):
        x = self.fc1(x)
        x = torch.relu(x)
        x = self.fc2(x)
        return x

# 🧠 Dummy model and input
model = TinyNet()
input_tensor = torch.tensor([[0.5, -0.2, 0.9]])

# 🔄 Run forward pass to simulate output
with torch.no_grad():
    h = torch.relu(model.fc1(input_tensor))
    out = model.fc2(h)

# 🎯 Determine states based on neuron values
def get_states(hidden, output):
    states = {}
    for i, val in enumerate(hidden[0]):
        nid = f"L1N{i}"
        if val == 0:
            states[nid] = 'broken'
        elif val < 0.4:
            states[nid] = 'slow'
    for i, val in enumerate(output[0]):
        nid = f"L2N{i}"
        if val == 0:
            states[nid] = 'broken'
        elif val < 0.4:
            states[nid] = 'slow'
    return states

# 🔗 Extract weights properly
weights = [
    model.fc1.weight.detach().numpy().tolist(),  # Input → Hidden
    model.fc2.weight.detach().numpy().tolist()   # Hidden → Output
]

# 👁️ Visualize
layer_config = [3, 5, 2]
neuron_states = get_states(h, out)
visualize(layer_config, weights, neuron_states)
