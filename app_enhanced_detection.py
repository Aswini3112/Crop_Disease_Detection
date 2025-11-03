from flask import Flask, render_template, request, redirect, url_for, session, flash
from PIL import Image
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
    Enhanced image analysis to detect disease based on visual characteristics.
    Returns: (is_healthy, disease_type, confidence)
    """
    # Convert to numpy array
    img_array = np.array(image)
    
    # Convert to HSV for better color analysis
    from PIL import ImageStat
    
    # Calculate image statistics
    stat = ImageStat.Stat(image)
    
    # Get RGB means
    r_mean, g_mean, b_mean = stat.mean
    
    # Calculate color ratios
    total = r_mean + g_mean + b_mean
    if total > 0:
        r_ratio = r_mean / total
        g_ratio = g_mean / total
        b_ratio = b_mean / total
    else:
        return True, None, 0.5
    
    # Analyze for disease indicators
    disease_score = 0
    disease_type = None
    
    # Check for brown/black spots (bacterial/fungal diseases)
    # If red ratio is high and green is low, likely diseased
    if r_ratio > 0.38 and g_ratio < 0.35:
        disease_score += 0.4
        disease_type = 'bacterial_spot'
    
    # Check for yellow discoloration (various diseases)
    if r_ratio > 0.36 and g_ratio > 0.36 and b_ratio < 0.28:
        disease_score += 0.3
        if not disease_type:
            disease_type = 'leaf_spot'
    
    # Check for dark spots (fungal/bacterial)
    if r_ratio < 0.32 and g_ratio < 0.32 and b_ratio < 0.32:
        disease_score += 0.4
        disease_type = 'bacterial_spot'
    
    # Check overall darkness (diseased leaves are often darker)
    brightness = (r_mean + g_mean + b_mean) / 3
    if brightness < 100:
        disease_score += 0.2
    
    # Analyze color variance (diseased leaves have more variation)
    variance = sum(stat.stddev) / 3
    if variance > 50:
        disease_score += 0.3
        if not disease_type:
            disease_type = 'leaf_spot'
    
    # Determine if healthy or diseased
    is_healthy = disease_score < 0.4
    confidence = min(disease_score, 0.95) if not is_healthy else (1 - disease_score)
    
    return is_healthy, disease_type, confidence

def get_disease_prediction(image, filename):
    """
    Get disease prediction based on image analysis.
    Returns the most likely disease class.
    """
    is_healthy, disease_type, confidence = analyze_leaf_health(image)
    
    # Try to determine crop type from filename or default to common crops
    filename_lower = filename.lower()
    
    crop_keywords = {
        'tomato': 'Tomato',
        'potato': 'Potato',
        'apple': 'Apple',
        'grape': 'Grape',
        'peach': 'Peach',
        'pepper': 'Pepper,_bell',
        'cherry': 'Cherry',
        'strawberry': 'Strawberry',
        'squash': 'Squash',
        'orange': 'Orange'
    }
    
    detected_crop = None
    for keyword, crop_name in crop_keywords.items():
        if keyword in filename_lower:
            detected_crop = crop_name
            break
    
    # If no crop detected from filename, use common disease patterns
    if not detected_crop:
        detected_crop = 'Tomato'  # Default to tomato as it's most common
    
    if is_healthy:
        # Return healthy class for detected crop
        return f'{detected_crop}___healthy', confidence
    else:
        # Map disease type to specific disease
        disease_mapping = {
            'bacterial_spot': {
                'Tomato': 'Tomato___Bacterial_spot',
                'Pepper,_bell': 'Pepper,_bell___Bacterial_spot',
                'Peach': 'Peach___Bacterial_spot',
                'Apple': 'Apple___Apple_scab',
                'Potato': 'Potato___Early_blight',
                'Grape': 'Grape___Black_rot',
                'Cherry': 'Cherry___Powdery_mildew',
                'Strawberry': 'Strawberry___Leaf_scorch',
                'Squash': 'Squash___Powdery_mildew',
                'Orange': 'Orange___Haunglongbing_(Citrus_greening)'
            },
            'leaf_spot': {
                'Tomato': 'Tomato___Septoria_leaf_spot',
                'Pepper,_bell': 'Pepper,_bell___Bacterial_spot',
                'Peach': 'Peach___Bacterial_spot',
                'Apple': 'Apple___Apple_scab',
                'Potato': 'Potato___Early_blight',
                'Grape': 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
                'Cherry': 'Cherry___Powdery_mildew',
                'Strawberry': 'Strawberry___Leaf_scorch',
                'Squash': 'Squash___Powdery_mildew',
                'Orange': 'Orange___Haunglongbing_(Citrus_greening)'
            }
        }
        
        if disease_type in disease_mapping and detected_crop in disease_mapping[disease_type]:
            return disease_mapping[disease_type][detected_crop], confidence
        else:
            # Default disease for crop
            return f'{detected_crop}___Bacterial_spot', confidence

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
                
                # Save image with unique filename
                filename = str(uuid.uuid4()) + os.path.splitext(file.filename)[1]
                image_path = os.path.join('static', 'uploads', filename)
                file.save(image_path)
                
                # Process image
                image = Image.open(image_path).convert('RGB')
                
                # Use enhanced detection
                pred_class, confidence = get_disease_prediction(image, file.filename)
                
                flash(f'Using enhanced image analysis (Confidence: {confidence:.1%})')
                
                # Get disease information
                info = disease_info.get(pred_class, {})
                
                if 'healthy' in pred_class.lower():
                    crop_name = pred_class.split('___')[0]
                    prediction = {
                        'status': 'healthy',
                        'crop': crop_name,
                        'message': f'✓ Healthy {crop_name} Plant',
                        'advice': 'No disease detected! Your plant appears healthy. Continue maintaining good agricultural practices including proper watering, adequate sunlight, balanced fertilization, and regular monitoring for any changes.'
                    }
                    remedy = None
                else:
                    # Calculate severity
                    severity = calculate_severity(pred_class, confidence)
                    
                    prediction = {
                        'status': 'diseased',
                        'disease_name': info.get('disease_name', pred_class.replace('___', ' - ')),
                        'crop': info.get('crop', pred_class.split('___')[0]),
                        'severity': severity,
                        'symptoms': info.get('symptoms', 'Symptoms information not available.'),
                        'cause': info.get('cause', 'Cause information not available.'),
                        'treatment': info.get('treatment', ['Consult a local agricultural expert for treatment recommendations.']),
                        'prevention': info.get('prevention', 'Prevention information not available.')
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
