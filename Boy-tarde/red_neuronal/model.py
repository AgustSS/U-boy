import torch
import torch.nn as nn

class CryptoCNN(nn.Module):
    def __init__(self):
        super(CryptoCNN, self).__init__()

        self.conv1 = nn.Conv1d(in_channels=1, out_channels=32, kernel_size=5)
        self.relu1 = nn.ReLU()

        self.conv2 = nn.Conv1d(in_channels=32, out_channels=64, kernel_size=5)
        self.relu2 = nn.ReLU()

        self.flatten = nn.Flatten()
        self.fc1 = nn.Linear(64 * (120 - 5 - 5 + 2), 64)  # calcular tamaño dinámico
        self.relu3 = nn.ReLU()

        self.fc2 = nn.Linear(64, 1)

    def forward(self, x):
        x = self.relu1(self.conv1(x))
        x = self.relu2(self.conv2(x))
        x = self.flatten(x)
        x = self.relu3(self.fc1(x))
        return self.fc2(x)
