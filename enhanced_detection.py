import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
import cv2

def analyze_rust_disease(image):
    """
    Enhanced rust disease detection focusing on orange/rust colored spots
    """
    # Convert to RGB and resize
    if image.mode != 'RGB':
        image = image.convert('RGB')
    image = image.resize((224, 224))
    
    # Convert to numpy array
    img_array = np.array(image)
    
    # Extract color channels
    r_channel = img_array[:, :, 0]
    g_channel = img_array[:, :, 1] 
    b_channel = img_array[:, :, 2]
    
    # Detect rust/orange colored areas (key for rust diseases)
    rust_mask = (
        (r_channel > 120) & (r_channel < 255) &  # Red component
        (g_channel > 60) & (g_channel < 180) &   # Orange/yellow component
        (b_channel < 120) &                       # Low blue component
        (r_channel > g_channel) &                 # Red dominates green
        (g_channel > b_channel)                   # Green dominates blue
    )
    rust_ratio = np.sum(rust_mask) / (224 * 224)
    
    # Detect yellow/orange pustules (rust spores)
    yellow_orange_mask = (
        (r_channel > 150) & 
        (g_channel > 100) & (g_channel < 200) &
        (b_channel < 100) &
        (abs(r_channel.astype(int) - g_channel.astype(int)) < 80)
    )
    pustule_ratio = np.sum(yellow_orange_mask) / (224 * 224)
    
    # Detect circular/spot patterns typical of rust
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    circles = cv2.HoughCircles(gray, cv2.HOUGH_GRADIENT, 1, 20, 
                              param1=50, param2=30, minRadius=3, maxRadius=15)
    spot_count = len(circles[0]) if circles is not None else 0
    
    # Calculate rust confidence
    rust_confidence = 0.0
    
    if rust_ratio > 0.08 or pustule_ratio > 0.05:  # Strong rust indicators
        rust_confidence = min(0.95, (rust_ratio + pustule_ratio) * 8)
        return True, 'rust', rust_confidence
    elif rust_ratio > 0.04 or pustule_ratio > 0.03:  # Moderate rust indicators
        rust_confidence = min(0.80, (rust_ratio + pustule_ratio) * 10)
        return True, 'rust', rust_confidence
    
    return False, None, 0.0

def analyze_leaf_health_enhanced(image):
    """
    Enhanced disease detection with better accuracy for different diseases
    """
    # Convert to RGB if needed
    if image.mode != 'RGB':
        image = image.convert('RGB')
    
    # Resize for consistent analysis
    image = image.resize((224, 224))
    
    # Convert to numpy array for OpenCV operations
    img_array = np.array(image)
    
    # First check for rust diseases
    is_rust, rust_type, rust_confidence = analyze_rust_disease(image)
    if is_rust:
        return False, rust_type, rust_confidence
    
    # Extract color channels
    r_channel = img_array[:, :, 0]
    g_channel = img_array[:, :, 1]
    b_channel = img_array[:, :, 2]
    
    # Calculate color statistics
    r_mean = np.mean(r_channel)
    g_mean = np.mean(g_channel)
    b_mean = np.mean(b_channel)
    
    r_std = np.std(r_channel)
    g_std = np.std(g_channel)
    b_std = np.std(b_channel)
    
    brightness = (r_mean + g_mean + b_mean) / 3
    green_dominance = g_mean / (r_mean + 0.001)
    
    # Detect different disease patterns
    
    # 1. Black/Dark spots (bacterial diseases)
    black_spots = np.sum((r_channel < 80) & (g_channel < 80) & (b_channel < 80))
    black_ratio = black_spots / (224 * 224)
    
    # 2. Brown spots (fungal diseases)
    brown_spots = np.sum(
        (r_channel > 60) & (r_channel < 140) &
        (g_channel > 40) & (g_channel < 120) &
        (b_channel > 20) & (b_channel < 100) &
        (r_channel > g_channel) & (g_channel > b_channel)
    )
    brown_ratio = brown_spots / (224 * 224)
    
    # 3. White patches (powdery mildew)
    white_patches = np.sum((r_channel > 200) & (g_channel > 200) & (b_channel > 200))
    white_ratio = white_patches / (224 * 224)
    
    # 4. Yellow areas (virus/nutrient deficiency)
    yellow_areas = np.sum(
        (r_channel > 180) & (g_channel > 180) & (b_channel < 120)
    )
    yellow_ratio = yellow_areas / (224 * 224)
    
    # 5. Edge detection for lesions
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    edge_density = np.sum(edges > 0) / (224 * 224)
    
    # 6. Color variation (spots create high variation)
    color_variation = (r_std + g_std + b_std) / 3
    
    # Decision logic with improved accuracy
    
    # Powdery mildew (white patches, high brightness)
    if white_ratio > 0.15 and brightness > 170:
        return False, 'powdery_mildew', min(0.90, white_ratio * 5)
    
    # Bacterial spot (dark/black spots)
    elif black_ratio > 0.08 or (black_ratio > 0.05 and edge_density > 0.15):
        return False, 'bacterial_spot', min(0.85, black_ratio * 8)
    
    # Fungal diseases (brown spots)
    elif brown_ratio > 0.12 or (brown_ratio > 0.08 and color_variation > 40):
        return False, 'fungal_disease', min(0.80, brown_ratio * 6)
    
    # Early blight (concentric rings, high variation)
    elif color_variation > 50 and edge_density > 0.20:
        return False, 'early_blight', min(0.85, color_variation / 60)
    
    # Virus/yellowing
    elif yellow_ratio > 0.25 and green_dominance < 1.0:
        return False, 'virus_yellowing', min(0.75, yellow_ratio * 3)
    
    # Healthy check - stricter criteria
    elif (green_dominance > 1.3 and color_variation < 25 and 
          black_ratio < 0.03 and brown_ratio < 0.05 and white_ratio < 0.10):
        return True, None, min(0.90, green_dominance / 1.5)
    
    # Default to diseased if uncertain
    else:
        return False, 'general_disease', 0.65

def map_disease_to_class_enhanced(disease_type, image_analysis=None):
    """
    Enhanced mapping of detected disease to specific class names
    """
    if disease_type == 'rust':
        # Rust diseases - most common in apples, pears, and stone fruits
        rust_diseases = [
            'Apple___Cedar_apple_rust',  # Most common rust
            'Cherry___Powdery_mildew',   # Similar appearance
        ]
        return rust_diseases[0]  # Default to Apple Cedar rust
    
    elif disease_type == 'bacterial_spot':
        bacterial_diseases = [
            'Tomato___Bacterial_spot',
            'Peach___Bacterial_spot', 
            'Pepper,_bell___Bacterial_spot',
        ]
        return bacterial_diseases[0]
    
    elif disease_type == 'fungal_disease':
        fungal_diseases = [
            'Apple___Black_rot',
            'Grape___Black_rot',
            'Strawberry___Leaf_scorch',
        ]
        return fungal_diseases[0]
    
    elif disease_type == 'early_blight':
        blight_diseases = [
            'Tomato___Early_blight',
            'Potato___Early_blight',
            'Tomato___Target_Spot',
        ]
        return blight_diseases[0]
    
    elif disease_type == 'powdery_mildew':
        mildew_diseases = [
            'Cherry___Powdery_mildew',
            'Squash___Powdery_mildew',
        ]
        return mildew_diseases[0]
    
    elif disease_type == 'virus_yellowing':
        virus_diseases = [
            'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
            'Orange___Haunglongbing_(Citrus_greening)',
        ]
        return virus_diseases[0]
    
    else:
        return 'Apple___Cedar_apple_rust'  # Default for unknown diseases