"""Minimal training script for testing autolab."""
import random
import time

print("Starting training...")
for epoch in range(5):
    loss = 1.0 - (epoch * 0.15) + random.uniform(-0.05, 0.05)
    print(f"epoch {epoch+1}/5  loss={loss:.4f}")
    time.sleep(5)

final_metric = 0.5 + random.uniform(0, 0.3)
print(f"metric: {final_metric:.4f}")
print("Training complete.")
