# Crop Disease Dataset

## Dataset Structure

```
dataset/
├── train/           # Training images (70%)
├── validation/      # Validation images (15%)  
├── test/           # Test images (15%)
└── README.md       # This file
```

## Disease Classes Supported

### Rust Diseases
- **Apple___Cedar_apple_rust** - Cedar apple rust on apple leaves
- **Pear___Rust** - Pear rust disease with orange pustules
- **Stone_Fruit___Rust** - Rust on peach, plum, cherry trees

### Bacterial Diseases  
- **Tomato___Bacterial_spot** - Bacterial spot on tomato leaves
- **Peach___Bacterial_spot** - Bacterial spot on peach leaves
- **Pepper,_bell___Bacterial_spot** - Bacterial spot on bell peppers

### Fungal Diseases
- **Apple___Black_rot** - Black rot fungal disease
- **Grape___Black_rot** - Black rot on grape leaves
- **Tomato___Early_blight** - Early blight with target spots
- **Potato___Early_blight** - Early blight on potato plants

### Healthy Plants
- **Apple___healthy** - Healthy apple leaves
- **Pear___healthy** - Healthy pear leaves  
- **Tomato___healthy** - Healthy tomato plants
- **Potato___healthy** - Healthy potato plants

## Image Requirements

- **Format**: JPG, PNG
- **Size**: Minimum 224x224 pixels
- **Quality**: Clear, well-lit images
- **Focus**: Single leaf or plant part showing disease symptoms
- **Background**: Natural outdoor lighting preferred

## Data Collection Guidelines

1. **Rust Diseases**: Look for orange/yellow pustules, circular spots
2. **Bacterial Spots**: Dark spots with yellow halos
3. **Fungal Diseases**: Brown/black lesions, concentric rings
4. **Healthy Plants**: Vibrant green color, no spots or lesions

## Usage

To add new images:
1. Place images in appropriate disease folder
2. Use descriptive filenames (e.g., `apple_rust_001.jpg`)
3. Ensure images show clear disease symptoms
4. Maintain balanced dataset across all classes

## Dataset Statistics

- **Total Classes**: 38 disease + healthy combinations
- **Recommended Images per Class**: 100-500 images
- **Current Status**: Structure created, ready for image collection

## Data Sources

Recommended sources for disease images:
- Agricultural extension services
- Plant pathology databases
- Field photography
- Research institutions
- Farmer submissions

## Model Training

Use this dataset structure with:
- PyTorch ImageFolder dataset loader
- Data augmentation (rotation, flip, brightness)
- Transfer learning with ResNet/EfficientNet
- Cross-validation for robust evaluation