import numpy as np
from neuroscope import visualize
class NeuralNetwork:
    def __init__(self, input_size):
        """
        Initializes a 3-neuron neural network.

        Args:
            input_size (int): The number of input features.
        """
        self.input_size = input_size
        # Initialize weights randomly for the connections between the input layer and the single hidden layer neuron
        self.weights_input_hidden = np.random.rand(self.input_size, 1)

        # Initialize bias for the single hidden layer neuron
        self.bias_hidden = np.random.rand(1)

        # Initialize weights randomly for the connection between the hidden layer neuron and the single output layer neuron
        self.weights_hidden_output = np.random.rand(1, 1)

        # Initialize bias for the single output layer neuron
        self.bias_output = np.random.rand(1)

    def sigmoid(self, x):
        """
        Sigmoid activation function.

        Args:
            x (numpy.ndarray): Input value.

        Returns:
            numpy.ndarray: Output of the sigmoid function.
        """
        return 1 / (1 + np.exp(-x))

    def forward(self, inputs):
        """
        Performs a forward pass through the neural network.

        Args:
            inputs (numpy.ndarray): Input data of shape (number_of_samples, input_size).

        Returns:
            numpy.ndarray: Output of the neural network.
        """
        # Hidden layer calculation
        hidden_layer_input = np.dot(inputs, self.weights_input_hidden) + self.bias_hidden
        self.hidden_layer_output = self.sigmoid(hidden_layer_input)

        # Output layer calculation
        output_layer_input = np.dot(self.hidden_layer_output, self.weights_hidden_output) + self.bias_output
        self.output = self.sigmoid(output_layer_input)

        return self.output

if __name__ == '__main__':
    # Example usage:
    input_size = 4  # Example: 4 input features
    nn = NeuralNetwork(input_size)

    # Example input data (one sample with 4 features)
    input_data = np.array([[0.1, 0.5, 0.2, 0.9]])

    # Perform forward pass
    output = nn.forward(input_data)

    print("Input Data:", input_data)
    print("Output of the Neural Network:", output)
    visualize(nn)