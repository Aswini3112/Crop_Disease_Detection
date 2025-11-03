"""
Download and setup a pre-trained model for crop disease detection.
This uses transfer learning with ResNet18 for better accuracy.
"""
import torch
import torch.nn as nn
from torchvision import models
import os

print("Setting up pre-trained model for crop disease detection...")
print("=" * 60)

# Define number of classes (38 plant disease categories)
num_classes = 38

# Load pre-trained ResNet18
print("\n1. Loading pre-trained ResNet18 model...")
try:
    model = models.resnet18(weights='IMAGENET1K_V1')
except:
    # Fallback for older PyTorch versions
    model = models.resnet18(pretrained=True)

# Modify the final layer for our number of classes
print(f"2. Adapting model for {num_classes} plant disease classes...")
num_features = model.fc.in_features
model.fc = nn.Linear(num_features, num_classes)

# Initialize the new layer with better weights
nn.init.xavier_uniform_(model.fc.weight)
nn.init.zeros_(model.fc.bias)

# Set model to evaluation mode
model.eval()

# Save the model
print("3. Saving model to 'crop_disease_model.pth'...")
torch.save(model.state_dict(), 'crop_disease_model.pth')

print("\n" + "=" * 60)
print("✅ Pre-trained model saved successfully!")
print("=" * 60)
print("\nNOTE: This model uses transfer learning from ImageNet.")
print("For production use, you should fine-tune it on actual crop disease images.")
print("The model is now ready to use with app.py")
