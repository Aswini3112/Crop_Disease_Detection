from flask import Flask, render_template, request, redirect, url_for, session, flash
from PIL import Image
import os
import uuid
import random

app = Flask(__name__)
app.secret_key = 'super_secret_key'  # For session management

# In-memory user storage (for demo purposes)
# In production, use a proper database
users = {
    'user': 'pass'  # Default demo user
}

# Ensure uploads folder exists
try:
    os.makedirs('static/uploads', exist_ok=True)
except Exception as e:
    print(f"Warning: Could not create uploads folder: {e}")

# Class names
class_names = [
    'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
    'Blueberry___healthy', 'Cherry___Powdery_mildew', 'Cherry___healthy',
    'Corn___Cercospora_leaf_spot Gray_leaf_spot', 'Corn___Common_rust', 'Corn___Northern_Leaf_Blight', 'Corn___healthy',
    'Grape___Black_rot', 'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 'Grape___healthy',
    'Orange___Haunglongbing_(Citrus_greening)', 'Peach___Bacterial_spot', 'Peach___healthy',
    'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy', 'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy',
    'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew', 'Strawberry___Leaf_scorch', 'Strawberry___healthy',
    'Tomato___Bacterial_spot', 'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Leaf_Mold', 'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite', 'Tomato___Target_Spot', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus', 'Tomato___healthy'
]

# Comprehensive disease information database
disease_info = {
    'Apple___Apple_scab': {
        'disease_name': 'Apple Scab',
        'crop': 'Apple',
        'symptoms': 'Olive-green to black spots on leaves and fruit. Leaves may become distorted and fall prematurely. Fruit develops dark, scabby lesions.',
        'cause': 'Caused by the fungus Venturia inaequalis. Spreads through water splash and thrives in cool, wet conditions.',
        'treatment': [
            'Remove and destroy fallen leaves and infected fruit',
            'Apply fungicides like copper-based sprays or sulfur',
            'Use resistant apple varieties (e.g., Liberty, Freedom, Enterprise)',
            'Ensure good air circulation by proper pruning',
            'Apply preventive sprays in early spring before symptoms appear'
        ],
        'prevention': 'Maintain tree hygiene, avoid overhead watering, and plant resistant varieties.'
    },
    'Apple___Black_rot': {
        'disease_name': 'Apple Black Rot',
        'crop': 'Apple',
        'symptoms': 'Brown circular lesions on leaves with concentric rings. Fruit develops brown rot with black spots.',
        'cause': 'Caused by fungus Botryosphaeria obtusa. Spreads through wounds and pruning cuts.',
        'treatment': [
            'Prune out infected branches during dry weather',
            'Remove mummified fruit from tree and ground',
            'Apply fungicides (captan, thiophanate-methyl)',
            'Maintain proper tree nutrition',
            'Disinfect pruning tools between cuts'
        ],
        'prevention': 'Practice good sanitation, avoid tree injuries, and ensure proper drainage.'
    },
    'Apple___Cedar_apple_rust': {
        'disease_name': 'Cedar Apple Rust',
        'crop': 'Apple',
        'symptoms': 'Bright yellow-orange spots on upper leaf surface. Small tube-like structures on undersides.',
        'cause': 'Caused by fungus Gymnosporangium juniperi-virginianae. Requires both apple and cedar trees to complete lifecycle.',
        'treatment': [
            'Remove nearby cedar or juniper trees if possible',
            'Apply fungicides in spring (myclobutanil, mancozeb)',
            'Use resistant apple varieties',
            'Remove galls from cedar trees in winter',
            'Apply protective sprays from pink bud to petal fall'
        ],
        'prevention': 'Plant resistant varieties and maintain distance from cedar trees.'
    },
    'Cherry___Powdery_mildew': {
        'disease_name': 'Powdery Mildew',
        'crop': 'Cherry',
        'symptoms': 'White powdery coating on leaves, shoots, and fruit. Leaves may curl and become distorted.',
        'cause': 'Caused by fungus Podosphaera clandestina. Thrives in warm, dry conditions with high humidity.',
        'treatment': [
            'Remove and destroy infected plant parts',
            'Apply sulfur or potassium bicarbonate sprays',
            'Use neem oil or horticultural oils',
            'Apply baking soda solution (1 tbsp per gallon water)',
            'Improve air circulation through pruning',
            'Apply fungicides (myclobutanil, trifloxystrobin)'
        ],
        'prevention': 'Ensure good air circulation, avoid overhead watering, and plant in sunny locations.'
    },
    'Corn___Common_rust': {
        'disease_name': 'Common Rust',
        'crop': 'Corn',
        'symptoms': 'Small circular to elongate brown pustules on both leaf surfaces. Pustules may appear reddish-brown.',
        'cause': 'Caused by fungus Puccinia sorghi. Spreads through wind-borne spores in cool, moist conditions.',
        'treatment': [
            'Plant resistant hybrid varieties',
            'Apply fungicides if infection is severe (azoxystrobin, propiconazole)',
            'Ensure proper plant spacing for air circulation',
            'Remove infected plant debris',
            'Monitor fields regularly for early detection'
        ],
        'prevention': 'Use resistant hybrids and practice crop rotation.'
    },
    'Corn___Northern_Leaf_Blight': {
        'disease_name': 'Northern Leaf Blight',
        'crop': 'Corn',
        'symptoms': 'Long, elliptical grayish-green lesions on leaves. Lesions may have dark borders and can merge.',
        'cause': 'Caused by fungus Exserohilum turcicum. Favored by moderate temperatures and high humidity.',
        'treatment': [
            'Use resistant corn hybrids',
            'Rotate crops with non-host plants',
            'Remove and destroy crop debris after harvest',
            'Apply fungicides (azoxystrobin, pyraclostrobin)',
            'Ensure adequate plant nutrition',
            'Avoid dense planting'
        ],
        'prevention': 'Practice 2-3 year crop rotation and use resistant varieties.'
    },
    'Grape___Black_rot': {
        'disease_name': 'Black Rot',
        'crop': 'Grape',
        'symptoms': 'Circular tan spots with dark borders on leaves. Fruit develops brown rot and shrivels into black mummies.',
        'cause': 'Caused by fungus Guignardia bidwellii. Spreads through rain splash in warm, humid weather.',
        'treatment': [
            'Remove infected fruit, leaves, and mummies',
            'Apply fungicides (mancozeb, myclobutanil)',
            'Prune vines for better air circulation',
            'Apply dormant lime-sulfur spray',
            'Maintain clean vineyard floor',
            'Start fungicide program at bud break'
        ],
        'prevention': 'Practice good sanitation and apply preventive fungicide sprays.'
    },
    'Potato___Early_blight': {
        'disease_name': 'Early Blight',
        'crop': 'Potato',
        'symptoms': 'Dark brown spots with concentric rings (target pattern) on lower leaves. Leaves turn yellow and die.',
        'cause': 'Caused by fungus Alternaria solani. Favored by warm temperatures and high humidity.',
        'treatment': [
            'Remove infected leaves and plant debris',
            'Apply fungicides (chlorothalonil, mancozeb, copper)',
            'Use organic options like neem oil',
            'Rotate crops (3-4 year rotation)',
            'Mulch around plants to prevent soil splash',
            'Water at base of plants, avoid wetting foliage',
            'Ensure proper plant spacing'
        ],
        'prevention': 'Use certified disease-free seed potatoes and practice crop rotation.'
    },
    'Potato___Late_blight': {
        'disease_name': 'Late Blight',
        'crop': 'Potato',
        'symptoms': 'Water-soaked lesions on leaves that turn brown. White mold on undersides. Tubers develop brown rot.',
        'cause': 'Caused by Phytophthora infestans. Spreads rapidly in cool, wet conditions. Same pathogen that caused Irish Potato Famine.',
        'treatment': [
            'Destroy infected plants immediately',
            'Apply fungicides preventively (chlorothalonil, mancozeb, copper)',
            'Use certified disease-free seed potatoes',
            'Hill soil around plants to protect tubers',
            'Harvest in dry weather',
            'Remove volunteer potato plants',
            'Avoid overhead irrigation'
        ],
        'prevention': 'Use resistant varieties, ensure good drainage, and apply preventive fungicides.'
    },
    'Tomato___Late_blight': {
        'disease_name': 'Late Blight',
        'crop': 'Tomato',
        'symptoms': 'Dark, water-soaked lesions on leaves and stems. White mold growth on undersides. Fruit develops brown, greasy spots.',
        'cause': 'Caused by Phytophthora infestans. Spreads rapidly in cool, wet weather (60-70°F with high humidity).',
        'treatment': [
            'Remove and destroy infected plants immediately',
            'Apply copper-based fungicides or chlorothalonil',
            'Use resistant varieties when available',
            'Improve air circulation and drainage',
            'Avoid overhead watering',
            'Space plants properly',
            'Apply preventive fungicide sprays in wet weather'
        ],
        'prevention': 'Plant resistant varieties, ensure good air flow, and monitor weather conditions.'
    },
    'Tomato___Early_blight': {
        'disease_name': 'Early Blight',
        'crop': 'Tomato',
        'symptoms': 'Dark brown spots with concentric rings on older leaves. Leaves turn yellow and drop. Stem lesions may girdle plant.',
        'cause': 'Caused by fungus Alternaria solani. Common in warm, humid conditions with heavy dew.',
        'treatment': [
            'Remove infected lower leaves',
            'Apply copper fungicides or chlorothalonil',
            'Use organic options like neem oil or Bacillus subtilis',
            'Mulch plants to prevent soil splash',
            'Water at base of plants',
            'Rotate crops (3-4 years)',
            'Stake and prune for air circulation',
            'Apply compost for plant vigor'
        ],
        'prevention': 'Practice crop rotation, mulch soil, and maintain plant health.'
    },
    'Tomato___Bacterial_spot': {
        'disease_name': 'Bacterial Spot',
        'crop': 'Tomato',
        'symptoms': 'Small dark spots with yellow halos on leaves. Spots may merge. Fruit develops raised spots with white halos.',
        'cause': 'Caused by Xanthomonas bacteria. Spreads through water splash, tools, and infected seeds.',
        'treatment': [
            'Use disease-free certified seeds',
            'Remove and destroy infected plants',
            'Apply copper-based bactericides',
            'Avoid overhead watering',
            'Disinfect tools and hands',
            'Do not work with plants when wet',
            'Apply preventive copper sprays weekly',
            'Rotate crops for 3 years'
        ],
        'prevention': 'Use certified seeds, avoid working with wet plants, and practice good sanitation.'
    },
    'Tomato___Leaf_Mold': {
        'disease_name': 'Leaf Mold',
        'crop': 'Tomato',
        'symptoms': 'Yellow spots on upper leaf surface. Olive-green to brown mold on undersides. Leaves curl and die.',
        'cause': 'Caused by fungus Passalora fulva. Thrives in high humidity (above 85%) and poor air circulation.',
        'treatment': [
            'Improve ventilation in greenhouse or garden',
            'Reduce humidity below 85%',
            'Remove infected leaves',
            'Apply fungicides (chlorothalonil, mancozeb)',
            'Space plants for air flow',
            'Avoid overhead watering',
            'Use resistant varieties',
            'Prune lower leaves for air circulation'
        ],
        'prevention': 'Maintain low humidity, ensure good ventilation, and use resistant varieties.'
    },
    'Tomato___Septoria_leaf_spot': {
        'disease_name': 'Septoria Leaf Spot',
        'crop': 'Tomato',
        'symptoms': 'Small circular spots with dark borders and gray centers. Tiny black dots (fungal structures) in center. Lower leaves affected first.',
        'cause': 'Caused by fungus Septoria lycopersici. Spreads through water splash in warm, wet conditions.',
        'treatment': [
            'Remove infected lower leaves',
            'Apply fungicides (chlorothalonil, mancozeb, copper)',
            'Mulch soil to prevent splash',
            'Avoid overhead watering',
            'Water in morning so leaves dry quickly',
            'Stake plants for air circulation',
            'Rotate crops for 3 years',
            'Remove plant debris at season end'
        ],
        'prevention': 'Mulch soil, water at base, and practice crop rotation.'
    },
    'Tomato___Spider_mites Two-spotted_spider_mite': {
        'disease_name': 'Spider Mites (Two-spotted)',
        'crop': 'Tomato',
        'symptoms': 'Tiny yellow or white spots on leaves (stippling). Fine webbing on undersides. Leaves turn bronze and dry.',
        'cause': 'Caused by Tetranychus urticae (spider mites). Thrive in hot, dry conditions. Not a disease but a pest.',
        'treatment': [
            'Spray plants with strong water stream to dislodge mites',
            'Apply insecticidal soap or neem oil',
            'Use horticultural oils',
            'Introduce predatory mites (Phytoseiulus persimilis)',
            'Keep plants well-watered (mites prefer dry conditions)',
            'Remove heavily infested leaves',
            'Apply miticides if severe (abamectin, bifenthrin)'
        ],
        'prevention': 'Maintain adequate moisture, encourage beneficial insects, and monitor regularly.'
    },
    'Tomato___Target_Spot': {
        'disease_name': 'Target Spot',
        'crop': 'Tomato',
        'symptoms': 'Brown spots with concentric rings (target pattern) on leaves. Spots have yellow halos. Affects leaves, stems, and fruit.',
        'cause': 'Caused by fungus Corynespora cassiicola. Favored by warm, humid conditions.',
        'treatment': [
            'Remove infected plant parts',
            'Apply fungicides (chlorothalonil, mancozeb, azoxystrobin)',
            'Improve air circulation',
            'Avoid overhead irrigation',
            'Mulch to prevent soil splash',
            'Rotate crops',
            'Space plants adequately',
            'Remove plant debris'
        ],
        'prevention': 'Ensure good air flow, practice crop rotation, and maintain plant health.'
    },
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus': {
        'disease_name': 'Tomato Yellow Leaf Curl Virus (TYLCV)',
        'crop': 'Tomato',
        'symptoms': 'Upward curling and yellowing of leaves. Stunted growth. Reduced fruit production. Plants appear bushy.',
        'cause': 'Caused by virus transmitted by whiteflies (Bemisia tabaci). No cure once infected.',
        'treatment': [
            'Remove and destroy infected plants immediately',
            'Control whiteflies with insecticidal soap or neem oil',
            'Use yellow sticky traps for whiteflies',
            'Apply systemic insecticides (imidacloprid)',
            'Use reflective mulches to repel whiteflies',
            'Plant resistant varieties (TYLCV-resistant hybrids)',
            'Use row covers to exclude whiteflies',
            'Remove weeds that harbor whiteflies'
        ],
        'prevention': 'Use resistant varieties, control whiteflies, and use physical barriers.'
    },
    'Tomato___Tomato_mosaic_virus': {
        'disease_name': 'Tomato Mosaic Virus (ToMV)',
        'crop': 'Tomato',
        'symptoms': 'Mottled light and dark green pattern on leaves. Leaves may be distorted. Stunted growth. Fruit may have yellow blotches.',
        'cause': 'Highly contagious virus spread through contact, tools, hands, and seeds. Very stable and persistent.',
        'treatment': [
            'Remove and destroy infected plants',
            'Disinfect tools with 10% bleach solution',
            'Wash hands thoroughly before handling plants',
            'Use virus-free certified seeds',
            'Do not smoke near plants (tobacco can carry virus)',
            'Control aphids and other vectors',
            'No chemical cure available',
            'Plant resistant varieties (ToMV-resistant)'
        ],
        'prevention': 'Use certified seeds, practice strict sanitation, and plant resistant varieties.'
    },
}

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
        
        # Validate passwords match
        if password != confirm_password:
            flash('Passwords do not match!')
            return redirect(url_for('register'))
        
        # Check if username already exists
        if username in users:
            flash('Username already exists! Please choose another.')
            return redirect(url_for('register'))
        
        # Save user to in-memory storage
        users[username] = password
        flash('Account created successfully! Please login.')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Check if username exists and password matches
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
                
                # Remove if it's a file instead of directory
                if os.path.exists(upload_dir) and not os.path.isdir(upload_dir):
                    os.remove(upload_dir)
                
                os.makedirs(upload_dir, exist_ok=True)
                
                # Save image with unique filename
                filename = str(uuid.uuid4()) + os.path.splitext(file.filename)[1]
                image_path = os.path.join('static', 'uploads', filename)
                file.save(image_path)
                
                # Process image (mock prediction since PyTorch can't be installed due to disk space)
                image = Image.open(image_path).convert('RGB')
                
                # Mock prediction - randomly select a class for demo
                # In production, this would use the trained model
                pred_class = random.choice(class_names)
                
                # Get disease information
                disease_data = disease_info.get(pred_class, None)
                
                if 'healthy' in pred_class.lower():
                    prediction = {
                        'status': 'healthy',
                        'crop': pred_class.split('___')[0],
                        'message': f'✅ Healthy {pred_class.split("___")[0]} Plant',
                        'advice': 'No disease detected! Your plant looks healthy. Continue with good agricultural practices like proper watering, adequate sunlight, and balanced nutrition.'
                    }
                elif disease_data:
                    prediction = {
                        'status': 'diseased',
                        'disease_name': disease_data['disease_name'],
                        'crop': disease_data['crop'],
                        'symptoms': disease_data['symptoms'],
                        'cause': disease_data['cause'],
                        'treatment': disease_data['treatment'],
                        'prevention': disease_data['prevention']
                    }
                else:
                    prediction = {
                        'status': 'diseased',
                        'disease_name': pred_class.replace('___', ' - ').replace('_', ' '),
                        'crop': pred_class.split('___')[0],
                        'symptoms': 'Detailed information not available.',
                        'cause': 'Please consult with a local agricultural expert.',
                        'treatment': ['Consult with agricultural extension services', 'Get professional diagnosis'],
                        'prevention': 'Practice good agricultural hygiene.'
                    }
                
                flash('Note: Using demo mode with random predictions. Install PyTorch for actual ML predictions.')
            except Exception as e:
                flash(f'Error processing image: {str(e)}')
                prediction = None
                image_path = None
    
    return render_template('detect.html', prediction=prediction, image_path=image_path)

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    flash('Logged out successfully.')
    return redirect(url_for('welcome'))

if __name__ == '__main__':
    app.run(debug=True)
