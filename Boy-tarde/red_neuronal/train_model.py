import pandas as pd
import numpy as np
import torch
from torch.utils.data import Dataset, DataLoader
from model import CryptoCNN
import torch.optim as optim
import torch.nn as nn
import joblib
from sklearn.preprocessing import MinMaxScaler

WINDOW = 120
BATCH = 64
EPOCHS = 50
PATIENCE = 7

class CryptoDataset(Dataset):
    def __init__(self, prices, window=WINDOW):
        self.window = window
        self.prices = prices
        self.X, self.Y = self.create_sequences()

    def create_sequences(self):
        X, Y = [], []
        for i in range(len(self.prices) - self.window):
            X.append(self.prices[i:i+self.window])
            Y.append(self.prices[i+self.window])
        return np.array(X), np.array(Y)

    def __len__(self):
        return len(self.X)

    def __getitem__(self, idx):
        x = torch.tensor(self.X[idx], dtype=torch.float32).unsqueeze(0)
        y = torch.tensor(self.Y[idx], dtype=torch.float32)
        return x, y


if __name__ == "__main__":   # ← OBLIGATORIO EN WINDOWS
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"🔥 Entrenando en: {device}")

    torch.backends.cudnn.benchmark = True

    df = pd.read_csv("Boy-tarde/red_neuronal/train_data.csv")
    prices = df["close"].values.astype(float)

    scaler = MinMaxScaler()
    prices_scaled = scaler.fit_transform(prices.reshape(-1, 1)).flatten()
    joblib.dump(scaler, "scaler.pkl")

    dataset = CryptoDataset(prices_scaled)

    loader = DataLoader(
        dataset,
        batch_size=BATCH,
        shuffle=True,
        num_workers=0,     # ← IMPORTANTE PARA WINDOWS
        pin_memory=True
    )

    model = CryptoCNN().to(device)
    criterion = nn.MSELoss()
    optimizer = optim.AdamW(model.parameters(), lr=0.001, weight_decay=1e-4)

    scheduler = optim.lr_scheduler.ReduceLROnPlateau(
        optimizer,
        patience=3,
        factor=0.5,
        verbose=True
    )

    best_loss = float("inf")
    counter = 0

    for epoch in range(EPOCHS):
        model.train()
        losses = []

        for X, Y in loader:
            X = X.to(device, non_blocking=True)
            Y = Y.to(device, non_blocking=True)

            pred = model(X).squeeze()
            loss = criterion(pred, Y)

            optimizer.zero_grad()
            loss.backward()
            optimizer.step()

            losses.append(loss.item())

        epoch_loss = np.mean(losses)
        scheduler.step(epoch_loss)

        print(f"Epoch {epoch+1}/{EPOCHS} - Loss: {epoch_loss:.6f}")

        if epoch_loss < best_loss:
            best_loss = epoch_loss
            counter = 0
            torch.save(model.state_dict(), "crypto_cnn.pth")
        else:
            counter += 1
            if counter >= PATIENCE:
                print("🛑 Early stopping activado")
                break

    print("✔️ Modelo guardado como crypto_cnn.pth")
