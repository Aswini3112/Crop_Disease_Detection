from PIL import Image
import os

# Create a simple test image
img = Image.new('RGB', (224, 224), color=(73, 109, 137))
test_image_path = 'test_leaf.jpg'
img.save(test_image_path)
print(f"Test image created: {test_image_path}")

# Verify uploads directory
if os.path.isdir('static/uploads'):
    print("✓ static/uploads is a directory")
else:
    print("✗ static/uploads is NOT a directory")
