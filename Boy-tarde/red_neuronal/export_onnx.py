import torch
from model import CryptoCNN

model = CryptoCNN()
model.load_state_dict(torch.load("Boy-tarde/red_neuronal/crypto_cnn.pth", map_location="cpu"))
model.eval()

example = torch.randn(1, 1, 120)
scripted = torch.jit.trace(model, example)
scripted.save("crypto_cnn.pt")

print("Modelo exportado como TorchScript")
