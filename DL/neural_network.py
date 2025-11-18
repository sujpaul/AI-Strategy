from manim import *
import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np

# Define a simple neural network class
class SimpleNN(nn.Module):
    def __init__(self):
        super(SimpleNN, self).__init__()
        self.fc1 = nn.Linear(2, 3)  # Input layer (2 neurons) to Hidden layer (3 neurons)
        self.fc2 = nn.Linear(3, 1)  # Hidden layer (3 neurons) to Output layer (1 neuron)

    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.sigmoid(self.fc2(x))
        return x

# Instantiate the neural network
model = SimpleNN()
optimizer = optim.Adam(model.parameters(), lr=0.01)
criterion = nn.MSELoss()

# Create a dataset
data = torch.tensor([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
targets = torch.tensor([[0.0], [1.0], [1.0], [0.0]])

# Train the network
for epoch in range(1000):
    optimizer.zero_grad()
    output = model(data)
    loss = criterion(output, targets)
    loss.backward()
    optimizer.step()

# Manim visualization
class NeuralNetworkScene(Scene):
    def construct(self):
        # Create circles representing neurons
        input_layer = VGroup(*[Circle(radius=0.2).set_fill(BLUE, opacity=0.5) for _ in range(2)])
        hidden_layer = VGroup(*[Circle(radius=0.2).set_fill(GREEN, opacity=0.5) for _ in range(3)])
        output_layer = VGroup(Circle(radius=0.2).set_fill(RED, opacity=0.5))

        # Arrange the layers
        input_layer.arrange(DOWN, buff=0.5).shift(LEFT * 3)
        hidden_layer.arrange(DOWN, buff=0.5)
        output_layer.arrange(DOWN, buff=0.5).shift(RIGHT * 3)

        # Draw connections
        connections = VGroup()
        for i in input_layer:
            for j in hidden_layer:
                connections.add(Line(i.get_center(), j.get_center()))
        for j in hidden_layer:
            for k in output_layer:
                connections.add(Line(j.get_center(), k.get_center()))

        # Animate the network
        self.play(Create(input_layer), Create(hidden_layer), Create(output_layer))
        self.play(Create(connections))
        self.wait(2)

# Run with: manim -pql script_name.py NeuralNetworkScene
