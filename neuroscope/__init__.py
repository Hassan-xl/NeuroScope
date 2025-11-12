from .core import NeuroScope
from .neuron import Neuron
from .connection import Connection

def visualize(arg1, weights=None, states=None, input_data=None):
    """
    Overloaded visualizer:
    - visualize(model [, input_data])      ← Automatic from model
    - visualize(layers, weights, states)   ← Manual
    """

    if isinstance(arg1, list):  # Old style: layer_config
        layers = arg1
        _launch_visualizer(layers, weights, states)

    else:  # New style: model
        model = arg1

        if input_data is not None:
            model.forward(input_data)

        # Extract weights and architecture
        layers = [
            model.weights_input_hidden.shape[0],
            model.weights_input_hidden.shape[1],
            model.weights_hidden_output.shape[1]
        ]
        weights = [
            model.weights_input_hidden.T.tolist(),
            model.weights_hidden_output.T.tolist()
        ]

        # Compute neuron states
        hidden_val = model.hidden_layer_output[0][0]
        output_val = model.output[0][0]
        states = {
            "L1N0": "broken" if hidden_val == 0 else "slow" if hidden_val < 0.4 else "active",
            "L2N0": "broken" if output_val == 0 else "slow" if output_val < 0.4 else "active"
        }

        _launch_visualizer(layers, weights, states)

def _launch_visualizer(layers, weights, states):
    neurons = []
    connections = []

    spacing_x = 1200 // (len(layers) + 1)
    neuron_map = {}

    # Neurons
    for layer_idx, count in enumerate(layers):
        spacing_y = 700 // (count + 1)
        for i in range(count):
            nid = f"L{layer_idx}N{i}"
            x = spacing_x * (layer_idx + 1)
            y = spacing_y * (i + 1)
            state = states.get(nid, "active") if states else "active"
            neuron = Neuron(nid, (x, y), state)
            neurons.append(neuron)
            neuron_map[nid] = neuron

    # Connections
    if weights:
        for layer_index, weight_matrix in enumerate(weights):
            for dest_idx, src_weights in enumerate(weight_matrix):
                for src_idx, w in enumerate(src_weights):
                    src_id = f"L{layer_index}N{src_idx}"
                    dest_id = f"L{layer_index+1}N{dest_idx}"
                    connections.append(Connection(src_id, dest_id, w))
    else:
        for i in range(len(layers) - 1):
            for a in range(layers[i]):
                for b in range(layers[i + 1]):
                    src_id = f"L{i}N{a}"
                    dest_id = f"L{i+1}N{b}"
                    connections.append(Connection(src_id, dest_id, 1.0))

    # Launch
    scope = NeuroScope(neurons, connections)
    scope.run()
