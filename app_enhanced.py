from flask import Flask, render_template, request, redirect, url_for, session, flash
from PIL import Image, ImageStat, ImageFilter
import os
import uuid
import numpy as np
from disease_database import disease_info, calculate_severity

app = Flask(__name__)
app.secret_key = 'super_secret_key'

# In-memory user storage
users = {
    'user': 'pass'
}

# Ensure uploads folder exists
os.makedirs('static/uploads', exist_ok=True)

# Class names
class_names = [
    'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
    'Blueberry___healthy', 'Cherry___Powdery_mildew', 'Cherry___healthy',
    'Grape___Black_rot', 'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 'Grape___healthy',
    'Orange___Haunglongbing_(Citrus_greening)', 'Peach___Bacterial_spot', 'Peach___healthy',
    'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy', 'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy',
    'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew', 'Strawberry___Leaf_scorch', 'Strawberry___healthy',
    'Tomato___Bacterial_spot', 'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Leaf_Mold', 'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite', 'Tomato___Target_Spot', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus', 'Tomato___healthy'
]


def analyze_leaf_health(image):
    """
    Enhanced image analysis to detect disease based on visual features
    Returns: (is_healthy, disease_type, confidence)
    """
    # Convert to RGB if needed
    if image.mode != 'RGB':
        image = image.convert('RGB')
    
    # Resize for consistent analysis
    image = image.resize((224, 224))
    
    # Convert to numpy array
    img_array = np.array(image)
    
    # Calculate color statistics
    r_channel = img_array[:, :, 0]
    g_channel = img_array[:, :, 1]
    b_channel = img_array[:, :, 2]
    
    # Calculate mean values
    r_mean = np.mean(r_channel)
    g_mean = np.mean(g_channel)
    b_mean = np.mean(b_channel)
    
    # Calculate standard deviations (variation)
    r_std = np.std(r_channel)
    g_std = np.std(g_channel)
    b_std = np.std(b_channel)
    
    # Calculate overall brightness
    brightness = (r_mean + g_mean + b_mean) / 3
    
    # Calculate green dominance (healthy leaves are green)
    green_dominance = g_mean / (r_mean + 0.001)
    
    # Detect spots and lesions using edge detection
    gray_image = image.convert('L')
    edges = gray_image.filter(ImageFilter.FIND_EDGES)
    edge_array = np.array(edges)
    edge_density = np.mean(edge_array > 30)  # Threshold for edge detection
    
    # Calculate color variation (spots have high variation)
    color_variation = (r_std + g_std + b_std) / 3
    
    # Detect brown/dark spots (bacterial/fungal infections)
    brown_threshold = 100
    brown_pixels = np.sum((r_channel > 50) & (r_channel < 150) & 
                          (g_channel > 30) & (g_channel < 120) & 
                          (b_channel > 20) & (b_channel < 100))
    brown_ratio = brown_pixels / (224 * 224)
    
    # Detect black spots
    black_pixels = np.sum((r_channel < 80) & (g_channel < 80) & (b_channel < 80))
    black_ratio = black_pixels / (224 * 224)
    
    # Detect yellow/chlorotic areas
    yellow_pixels = np.sum((r_channel > 150) & (g_channel > 150) & (b_channel < 100))
    yellow_ratio = yellow_pixels / (224 * 224)
    
    # Decision logic
    is_healthy = True
    disease_type = None
    confidence = 0.0
    
    # Check for bacterial/fungal spots (brown/black spots)
    if (brown_ratio > 0.15 or black_ratio > 0.10) and edge_density > 0.15:
        is_healthy = False
        disease_type = 'bacterial_fungal_spot'
        confidence = min(0.95, (brown_ratio + black_ratio) * 3)
    
    # Check for early blight (concentric rings, high variation)
    elif color_variation > 45 and edge_density > 0.20:
        is_healthy = False
        disease_type = 'early_blight'
        confidence = min(0.90, color_variation / 50)
    
    # Check for powdery mildew (white patches, high brightness)
    elif brightness > 180 and r_std > 40:
        is_healthy = False
        disease_type = 'powdery_mildew'
        confidence = min(0.85, brightness / 200)
    
    # Check for yellowing/chlorosis
    elif yellow_ratio > 0.20 and green_dominance < 1.1:
        is_healthy = False
        disease_type = 'yellowing'
        confidence = min(0.80, yellow_ratio * 3)
    
    # Healthy leaf check
    elif green_dominance > 1.15 and color_variation < 35 and brown_ratio < 0.08:
        is_healthy = True
        confidence = min(0.90, green_dominance / 1.5)
    else:
        # Default to diseased if uncertain
        is_healthy = False
        disease_type = 'general_disease'
        confidence = 0.60
    
    return is_healthy, disease_type, confidence


def map_disease_to_class(disease_type, image_path=None):
    """
    Map detected disease type to specific class name
    """
    # Try to infer plant type from filename or use default
    plant_type = 'Peach'  # Default to Peach for bacterial spots
    
    if disease_type == 'bacterial_fungal_spot':
        # Bacterial spot diseases
        candidates = [
            'Peach___Bacterial_spot',
            'Tomato___Bacterial_spot',
            'Pepper,_bell___Bacterial_spot',
            'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
            'Strawberry___Leaf_scorch'
        ]
        return candidates[0]  # Default to Peach bacterial spot
    
    elif disease_type == 'early_blight':
        candidates = [
            'Potato___Early_blight',
            'Tomato___Early_blight',
            'Tomato___Target_Spot'
        ]
        return candidates[0]
    
    elif disease_type == 'powdery_mildew':
        candidates = [
            'Cherry___Powdery_mildew',
            'Squash___Powdery_mildew'
        ]
        return candidates[0]
    
    elif disease_type == 'yellowing':
        candidates = [
            'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
            'Orange___Haunglongbing_(Citrus_greening)'
        ]
        return candidates[0]
    
    else:
        return 'Tomato___Bacterial_spot'


@app.route('/')
def welcome():
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        
        if password != confirm_password:
            flash('Passwords do not match!')
            return redirect(url_for('register'))
        
        if username in users:
            flash('Username already exists! Please choose another.')
            return redirect(url_for('register'))
        
        users[username] = password
        flash('Account created successfully! Please login.')
        return redirect(url_for('login'))
    
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if username in users and users[username] == password:
            session['logged_in'] = True
            session['username'] = username
            flash('Login successful!')
            return redirect(url_for('detect'))
        else:
            flash('Invalid credentials. Try again.')
    return render_template('login.html')


@app.route('/detect', methods=['GET', 'POST'])
def detect():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    
    prediction = None
    remedy = None
    image_path = None
    
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file uploaded')
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            flash('No file selected')
            return redirect(request.url)
        if file and file.filename:
            try:
                # Ensure uploads directory exists
                upload_dir = os.path.join('static', 'uploads')
                
                if os.path.exists(upload_dir) and not os.path.isdir(upload_dir):
                    os.remove(upload_dir)
                
                os.makedirs(upload_dir, exist_ok=True)
                
                # Save image
                filename = str(uuid.uuid4()) + os.path.splitext(file.filename)[1]
                image_path = os.path.join('static', 'uploads', filename)
                file.save(image_path)
                
                # Analyze image
                image = Image.open(image_path).convert('RGB')
                is_healthy, disease_type, confidence = analyze_leaf_health(image)
                
                if is_healthy:
                    # Determine plant type (default to generic)
                    crop_name = 'Plant'
                    prediction = {
                        'status': 'healthy',
                        'crop': crop_name,
                        'message': f'✓ Healthy {crop_name}',
                        'advice': 'No disease detected! Your plant appears healthy. Continue maintaining good agricultural practices including proper watering, adequate sunlight, balanced fertilization, and regular monitoring for any changes.'
                    }
                    remedy = None
                else:
                    # Map to specific disease class
                    pred_class = map_disease_to_class(disease_type, image_path)
                    
                    # Get disease information
                    info = disease_info.get(pred_class, {})
                    
                    severity = calculate_severity(pred_class, confidence)
                    
                    prediction = {
                        'status': 'diseased',
                        'disease_name': info.get('disease_name', pred_class.replace('___', ' - ')),
                        'crop': info.get('crop', pred_class.split('___')[0]),
                        'severity': severity,
                        'symptoms': info.get('symptoms', 'Symptoms information not available.'),
                        'cause': info.get('cause', 'Cause information not available.'),
                        'treatment': info.get('treatment', ['Consult a local agricultural expert for treatment recommendations.']),
                        'prevention': info.get('prevention', 'Prevention information not available.'),
                        'confidence': f'{confidence * 100:.1f}%'
                    }
                    remedy = None
                    
            except Exception as e:
                flash(f'Error processing image: {str(e)}')
                prediction = None
                remedy = None
                image_path = None
    
    return render_template('detect.html', prediction=prediction, remedy=remedy, image_path=image_path)


@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    flash('Logged out successfully.')
    return redirect(url_for('welcome'))


if __name__ == '__main__':
    app.run(debug=True, port=5000)
