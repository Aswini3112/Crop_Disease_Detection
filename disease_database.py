# Comprehensive disease information database
disease_info = {
    'Apple___Apple_scab': {
        'disease_name': 'Apple Scab',
        'crop': 'Apple',
        'symptoms': 'Olive-green to black spots on leaves and fruits. Leaves may become distorted and drop prematurely. Fruits develop dark, scabby lesions that can crack.',
        'cause': 'Caused by the fungus Venturia inaequalis. Thrives in cool, wet spring weather. Spreads through rain splash and wind.',
        'treatment': [
            'Remove and destroy fallen leaves and infected plant debris',
            'Apply copper-based fungicides or sulfur sprays during early spring',
            'Use resistant apple varieties like Liberty, Freedom, or Enterprise',
            'Prune trees to improve air circulation and reduce humidity',
            'Apply organic fungicides like neem oil every 7-14 days'
        ],
        'prevention': 'Plant resistant varieties, maintain proper spacing between trees, avoid overhead watering, and rake up fallen leaves in autumn to reduce fungal spores.'
    },
    'Apple___Black_rot': {
        'disease_name': 'Apple Black Rot',
        'crop': 'Apple',
        'symptoms': 'Purple spots on leaves that turn brown. Fruits develop brown rot starting at the blossom end. Cankers form on branches.',
        'cause': 'Caused by the fungus Botryosphaeria obtusa. Enters through wounds and spreads in warm, humid conditions.',
        'treatment': [
            'Prune out dead and diseased branches, cutting 6-8 inches below visible damage',
            'Remove mummified fruits from trees and ground',
            'Apply fungicides containing captan or thiophanate-methyl',
            'Disinfect pruning tools between cuts with 70% alcohol',
            'Improve tree nutrition with balanced fertilizer'
        ],
        'prevention': 'Remove all mummified fruits, prune regularly to improve air flow, avoid tree injuries, and apply preventive fungicides during bloom.'
    },
    'Apple___Cedar_apple_rust': {
        'disease_name': 'Cedar Apple Rust',
        'crop': 'Apple',
        'symptoms': 'Bright orange-yellow spots on upper leaf surfaces. Small, raised structures on leaf undersides. Premature leaf drop in severe cases.',
        'cause': 'Caused by the fungus Gymnosporangium juniperi-virginianae. Requires both apple and cedar/juniper trees to complete its life cycle.',
        'treatment': [
            'Remove nearby cedar or juniper trees within 2 miles if possible',
            'Apply fungicides like myclobutanil or propiconazole at bud break',
            'Remove galls from cedar trees in late winter',
            'Use resistant apple varieties like Freedom or Liberty',
            'Apply protective fungicides every 7-10 days during wet spring weather'
        ],
        'prevention': 'Plant resistant apple varieties, remove alternate hosts (cedar/juniper), and apply preventive fungicides from pink bud stage through petal fall.'
    },
    'Pear___Rust': {
        'disease_name': 'Pear Rust',
        'crop': 'Pear',
        'symptoms': 'Bright orange to yellow spots on upper leaf surfaces, often with a reddish border. Orange pustules on leaf undersides. Premature leaf drop and reduced fruit quality.',
        'cause': 'Caused by Gymnosporangium sabinae fungus. Alternates between pear trees and juniper species. Spreads through wind-borne spores.',
        'treatment': [
            'Remove infected leaves and destroy them immediately',
            'Apply copper-based fungicides during early spring',
            'Use systemic fungicides like tebuconazole or myclobutanil',
            'Remove nearby juniper trees if possible (within 500m)',
            'Prune trees to improve air circulation',
            'Apply fungicides every 10-14 days during wet periods'
        ],
        'prevention': 'Plant rust-resistant pear varieties, maintain distance from juniper trees, ensure good air circulation, and apply preventive fungicides in spring.'
    },
    'Stone_Fruit___Rust': {
        'disease_name': 'Stone Fruit Rust',
        'crop': 'Stone Fruit (Peach/Plum/Cherry)',
        'symptoms': 'Small orange to reddish-brown pustules on leaf undersides. Yellow spots on upper leaf surfaces. Premature defoliation and weakened trees.',
        'cause': 'Caused by various rust fungi including Tranzschelia species. Favored by warm, humid conditions and poor air circulation.',
        'treatment': [
            'Remove and destroy infected leaves',
            'Apply copper fungicides or sulfur sprays',
            'Use systemic fungicides like propiconazole',
            'Improve tree spacing and pruning for air flow',
            'Apply treatments every 7-10 days during active infection'
        ],
        'prevention': 'Choose resistant varieties, ensure proper spacing, prune for air circulation, avoid overhead watering, and monitor regularly for early detection.'
    },
    'Cherry___Powdery_mildew': {
        'disease_name': 'Powdery Mildew',
        'crop': 'Cherry',
        'symptoms': 'White powdery coating on leaves, shoots, and sometimes fruits. Leaves may curl, twist, and become distorted. Reduced fruit quality.',
        'cause': 'Caused by the fungus Podosphaera clandestina. Thrives in warm days and cool nights with high humidity but doesn\'t require free water.',
        'treatment': [
            'Remove and destroy infected plant parts immediately',
            'Apply sulfur-based fungicides or potassium bicarbonate sprays',
            'Use baking soda solution (1 tablespoon per gallon of water with a few drops of dish soap)',
            'Apply neem oil every 7-14 days',
            'Improve air circulation through proper pruning'
        ],
        'prevention': 'Plant in full sun with good air circulation, avoid overhead watering, space plants properly, and apply preventive fungicides in early spring.'
    },
    'Grape___Black_rot': {
        'disease_name': 'Black Rot',
        'crop': 'Grape',
        'symptoms': 'Circular tan spots with dark borders on leaves. Fruits develop light brown spots that enlarge and turn the entire berry into a black, shriveled mummy.',
        'cause': 'Caused by the fungus Guignardia bidwellii. Overwinters in mummified fruits and infected canes. Spreads during warm, wet weather.',
        'treatment': [
            'Remove and destroy all mummified berries from vines and ground',
            'Prune out infected canes and improve canopy air flow',
            'Apply fungicides containing mancozeb or captan from bud break through fruit set',
            'Remove infected leaves during the growing season',
            'Apply copper fungicides during dormant season'
        ],
        'prevention': 'Practice good sanitation by removing mummies and debris, prune for air circulation, apply preventive fungicides, and avoid overhead irrigation.'
    },
    'Grape___Esca_(Black_Measles)': {
        'disease_name': 'Esca (Black Measles)',
        'crop': 'Grape',
        'symptoms': 'Tiger-stripe pattern on leaves with yellow and dark brown areas. Dark spots on berries. Sudden vine collapse in severe cases.',
        'cause': 'Caused by a complex of fungi including Phaeomoniella chlamydospora. Enters through pruning wounds and spreads through the vascular system.',
        'treatment': [
            'Prune out dead and diseased wood during dry weather',
            'Apply wound protectants immediately after pruning',
            'Remove severely infected vines to prevent spread',
            'Improve vine nutrition with balanced fertilization',
            'Reduce vine stress through proper irrigation management'
        ],
        'prevention': 'Prune during dry weather, seal pruning wounds, avoid large cuts, maintain vine health through proper nutrition and water management.'
    },
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)': {
        'disease_name': 'Leaf Blight (Isariopsis Leaf Spot)',
        'crop': 'Grape',
        'symptoms': 'Small, dark brown to black spots on leaves that may have a yellow halo. Spots can merge causing large blighted areas. Premature defoliation.',
        'cause': 'Caused by the fungus Isariopsis clavispora. Favored by warm, humid conditions and poor air circulation.',
        'treatment': [
            'Remove infected leaves and destroy them',
            'Apply copper-based fungicides or mancozeb',
            'Improve air circulation through canopy management',
            'Avoid overhead watering and reduce leaf wetness',
            'Apply fungicides every 10-14 days during wet periods'
        ],
        'prevention': 'Maintain good canopy management, ensure proper spacing, remove fallen leaves, and apply preventive fungicides during susceptible periods.'
    },
    'Orange___Haunglongbing_(Citrus_greening)': {
        'disease_name': 'Huanglongbing (Citrus Greening)',
        'crop': 'Orange',
        'symptoms': 'Yellow shoots, blotchy mottled leaves, lopsided fruits with green ends. Fruits are bitter and small. Tree decline and eventual death.',
        'cause': 'Caused by the bacterium Candidatus Liberibacter. Transmitted by Asian citrus psyllid insects. No cure exists.',
        'treatment': [
            'Remove and destroy infected trees immediately to prevent spread',
            'Control psyllid vectors with insecticides (imidacloprid, thiamethoxam)',
            'Apply foliar nutritional sprays to support tree health',
            'Use systemic insecticides to protect new growth',
            'Monitor regularly for psyllids and disease symptoms'
        ],
        'prevention': 'Plant disease-free certified nursery stock, control psyllid populations aggressively, remove infected trees promptly, and maintain tree health.'
    },
    'Peach___Bacterial_spot': {
        'disease_name': 'Bacterial Spot',
        'crop': 'Peach',
        'symptoms': 'Small, dark purple to black spots on leaves that may fall out leaving holes. Sunken dark lesions on fruits. Severe defoliation weakens trees.',
        'cause': 'Caused by the bacterium Xanthomonas arboricola. Spreads through rain splash and enters through natural openings and wounds.',
        'treatment': [
            'Apply copper-based bactericides during dormant season',
            'Use resistant or tolerant peach varieties',
            'Remove and destroy severely infected plant material',
            'Apply protective copper sprays before rain events',
            'Improve air circulation through proper pruning'
        ],
        'prevention': 'Plant resistant varieties, avoid overhead irrigation, apply copper sprays preventively, prune for air flow, and avoid working with wet plants.'
    },
    'Pepper,_bell___Bacterial_spot': {
        'disease_name': 'Bacterial Spot',
        'crop': 'Bell Pepper',
        'symptoms': 'Small, dark brown spots with yellow halos on leaves. Raised, scabby lesions on fruits. Severe defoliation in advanced stages.',
        'cause': 'Caused by Xanthomonas bacteria. Spreads through water splash, contaminated tools, and infected seeds. Thrives in warm, humid conditions.',
        'treatment': [
            'Remove and destroy infected plants and debris',
            'Apply copper-based bactericides weekly',
            'Use drip irrigation instead of overhead watering',
            'Rotate crops with non-solanaceous plants for 2-3 years',
            'Disinfect tools and equipment between uses'
        ],
        'prevention': 'Use disease-free seeds and transplants, practice crop rotation, avoid overhead watering, space plants for air flow, and apply preventive copper sprays.'
    },
    'Potato___Early_blight': {
        'disease_name': 'Early Blight',
        'crop': 'Potato',
        'symptoms': 'Dark brown spots with concentric rings (target pattern) on lower leaves. Lesions on stems. Premature defoliation reduces yield.',
        'cause': 'Caused by the fungus Alternaria solani. Favored by warm temperatures, high humidity, and plant stress. Overwinters in plant debris.',
        'treatment': [
            'Remove infected lower leaves and destroy them',
            'Apply fungicides containing chlorothalonil or mancozeb',
            'Use organic options like copper fungicides or neem oil',
            'Improve plant nutrition, especially nitrogen',
            'Mulch around plants to prevent soil splash'
        ],
        'prevention': 'Rotate crops every 2-3 years, use certified disease-free seed potatoes, mulch to reduce splash, water at soil level, and apply preventive fungicides.'
    },
    'Potato___Late_blight': {
        'disease_name': 'Late Blight',
        'crop': 'Potato',
        'symptoms': 'Dark, water-soaked lesions on leaves and stems. White fuzzy growth on leaf undersides. Rapid plant collapse. Tubers develop brown rot.',
        'cause': 'Caused by Phytophthora infestans (same pathogen as Irish Potato Famine). Spreads rapidly in cool, wet weather.',
        'treatment': [
            'Destroy infected plants immediately - do not compost',
            'Apply fungicides containing chlorothalonil, mancozeb, or copper',
            'Harvest tubers quickly if disease appears',
            'Kill vines 2 weeks before harvest to protect tubers',
            'Do not save seed from infected crops'
        ],
        'prevention': 'Plant certified disease-free seed, ensure good drainage, avoid overhead watering, apply preventive fungicides in wet weather, and monitor regularly.'
    },
    'Squash___Powdery_mildew': {
        'disease_name': 'Powdery Mildew',
        'crop': 'Squash',
        'symptoms': 'White powdery spots on leaves and stems that spread to cover entire surfaces. Leaves turn yellow and die. Reduced fruit production.',
        'cause': 'Caused by fungi in the Erysiphales order. Thrives in warm days, cool nights, and high humidity. Doesn\'t require free water.',
        'treatment': [
            'Remove and destroy heavily infected leaves',
            'Apply sulfur-based fungicides or potassium bicarbonate',
            'Use milk spray (1 part milk to 9 parts water) weekly',
            'Apply neem oil or horticultural oil',
            'Improve air circulation around plants'
        ],
        'prevention': 'Plant resistant varieties, ensure good spacing and air flow, avoid overhead watering, apply preventive fungicides, and remove plant debris.'
    },
    'Strawberry___Leaf_scorch': {
        'disease_name': 'Leaf Scorch',
        'crop': 'Strawberry',
        'symptoms': 'Purple to reddish-brown spots on leaves that enlarge and develop tan centers. Leaves appear scorched. Reduced plant vigor and yield.',
        'cause': 'Caused by the fungus Diplocarpon earlianum. Spreads through water splash and favored by warm, humid conditions.',
        'treatment': [
            'Remove and destroy infected leaves',
            'Apply fungicides containing captan or copper',
            'Renovate strawberry beds after harvest',
            'Improve air circulation by thinning plants',
            'Avoid overhead irrigation during fruit development'
        ],
        'prevention': 'Plant resistant varieties, use certified disease-free plants, ensure good drainage and air flow, renovate beds annually, and apply preventive fungicides.'
    },
    'Tomato___Bacterial_spot': {
        'disease_name': 'Bacterial Spot',
        'crop': 'Tomato',
        'symptoms': 'Small, dark brown spots with yellow halos on leaves. Raised, corky lesions on fruits. Severe defoliation exposes fruits to sunscald.',
        'cause': 'Caused by Xanthomonas bacteria. Spreads through contaminated seeds, water splash, and infected transplants. Thrives in warm, wet conditions.',
        'treatment': [
            'Remove and destroy infected plants',
            'Apply copper-based bactericides weekly',
            'Use drip irrigation to keep foliage dry',
            'Rotate with non-solanaceous crops for 2-3 years',
            'Stake and prune plants for better air circulation'
        ],
        'prevention': 'Use disease-free seeds and transplants, avoid overhead watering, practice crop rotation, space plants properly, and apply preventive copper sprays.'
    },
    'Tomato___Early_blight': {
        'disease_name': 'Early Blight',
        'crop': 'Tomato',
        'symptoms': 'Dark brown spots with concentric rings on lower leaves. Stem lesions can girdle plants. Progressive defoliation from bottom up.',
        'cause': 'Caused by Alternaria solani fungus. Favored by warm, humid weather and plant stress. Overwinters in plant debris and soil.',
        'treatment': [
            'Remove infected lower leaves promptly',
            'Apply fungicides containing chlorothalonil, mancozeb, or copper',
            'Use organic options like neem oil or Bacillus subtilis',
            'Mulch heavily to prevent soil splash',
            'Improve plant nutrition and reduce stress'
        ],
        'prevention': 'Rotate crops, use resistant varieties, mulch plants, water at soil level, stake plants for air flow, and apply preventive fungicides.'
    },
    'Tomato___Late_blight': {
        'disease_name': 'Late Blight',
        'crop': 'Tomato',
        'symptoms': 'Large, dark, water-soaked lesions on leaves and stems. White mold on undersides in humid conditions. Rapid plant collapse. Fruit rot.',
        'cause': 'Caused by Phytophthora infestans. Spreads extremely rapidly in cool, wet weather. Can destroy entire crops in days.',
        'treatment': [
            'Destroy infected plants immediately - bag and dispose',
            'Apply fungicides containing chlorothalonil or copper immediately',
            'Remove all plant debris at season end',
            'Do not compost infected material',
            'Isolate healthy plants from infected areas'
        ],
        'prevention': 'Plant resistant varieties, ensure excellent drainage and air flow, avoid overhead watering, apply preventive fungicides in wet weather, monitor daily.'
    },
    'Tomato___Leaf_Mold': {
        'disease_name': 'Leaf Mold',
        'crop': 'Tomato',
        'symptoms': 'Pale green to yellow spots on upper leaf surfaces. Olive-green to gray fuzzy mold on undersides. Leaves curl and die.',
        'cause': 'Caused by the fungus Passalora fulva. Thrives in high humidity (above 85%) and warm temperatures. Common in greenhouses.',
        'treatment': [
            'Improve ventilation and reduce humidity below 85%',
            'Remove infected leaves immediately',
            'Apply fungicides containing chlorothalonil or copper',
            'Space plants wider for better air flow',
            'Avoid overhead watering and water in morning'
        ],
        'prevention': 'Use resistant varieties, ensure excellent ventilation, maintain humidity below 85%, space plants properly, and remove lower leaves.'
    },
    'Tomato___Septoria_leaf_spot': {
        'disease_name': 'Septoria Leaf Spot',
        'crop': 'Tomato',
        'symptoms': 'Small, circular spots with gray centers and dark borders on leaves. Tiny black specks (fungal structures) in spot centers. Progressive defoliation.',
        'cause': 'Caused by Septoria lycopersici fungus. Spreads through water splash. Overwinters in plant debris. Favored by warm, wet weather.',
        'treatment': [
            'Remove and destroy infected lower leaves',
            'Apply fungicides containing chlorothalonil or copper',
            'Mulch heavily to prevent soil splash',
            'Use drip irrigation instead of overhead watering',
            'Stake plants to keep foliage off ground'
        ],
        'prevention': 'Rotate crops for 2-3 years, remove all plant debris, mulch plants, water at soil level, space for air flow, and apply preventive fungicides.'
    },
    'Tomato___Spider_mites Two-spotted_spider_mite': {
        'disease_name': 'Spider Mites (Two-spotted Spider Mite)',
        'crop': 'Tomato',
        'symptoms': 'Tiny yellow or white speckles on leaves. Fine webbing on undersides. Leaves turn bronze, curl, and drop. Reduced plant vigor.',
        'cause': 'Caused by Tetranychus urticae (two-spotted spider mite). Thrives in hot, dry conditions. Reproduces rapidly.',
        'treatment': [
            'Spray plants with strong water jets to dislodge mites',
            'Apply insecticidal soap or neem oil every 3-5 days',
            'Use horticultural oil sprays',
            'Introduce predatory mites (Phytoseiulus persimilis)',
            'Increase humidity around plants'
        ],
        'prevention': 'Maintain adequate soil moisture, avoid over-fertilizing with nitrogen, encourage beneficial insects, monitor regularly, and spray preventively in hot weather.'
    },
    'Tomato___Target_Spot': {
        'disease_name': 'Target Spot',
        'crop': 'Tomato',
        'symptoms': 'Brown spots with concentric rings on leaves, stems, and fruits. Spots have yellow halos. Severe defoliation and fruit rot.',
        'cause': 'Caused by Corynespora cassiicola fungus. Favored by warm temperatures and high humidity. Spreads through water splash.',
        'treatment': [
            'Remove and destroy infected plant parts',
            'Apply fungicides containing chlorothalonil or azoxystrobin',
            'Improve air circulation through pruning and spacing',
            'Use drip irrigation to keep foliage dry',
            'Apply fungicides every 7-10 days during wet periods'
        ],
        'prevention': 'Use resistant varieties, ensure good drainage and air flow, avoid overhead watering, rotate crops, and apply preventive fungicides.'
    },
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus': {
        'disease_name': 'Tomato Yellow Leaf Curl Virus',
        'crop': 'Tomato',
        'symptoms': 'Upward curling and yellowing of leaves. Severe stunting of plants. Reduced fruit set and small, poor-quality fruits.',
        'cause': 'Caused by Tomato yellow leaf curl virus (TYLCV). Transmitted by whiteflies (Bemisia tabaci). No cure exists.',
        'treatment': [
            'Remove and destroy infected plants immediately',
            'Control whitefly populations with insecticides',
            'Use yellow sticky traps to monitor and trap whiteflies',
            'Apply systemic insecticides to transplants',
            'Use reflective mulches to repel whiteflies'
        ],
        'prevention': 'Use virus-resistant varieties, control whiteflies aggressively, use insect-proof netting, plant early to avoid peak whitefly populations, remove weeds.'
    },
    'Tomato___Tomato_mosaic_virus': {
        'disease_name': 'Tomato Mosaic Virus',
        'crop': 'Tomato',
        'symptoms': 'Mottled light and dark green patterns on leaves. Leaf distortion and fern-like appearance. Stunted growth. Uneven fruit ripening.',
        'cause': 'Caused by Tomato mosaic virus (ToMV). Spreads through contaminated hands, tools, and plant contact. Very stable and persistent.',
        'treatment': [
            'Remove and destroy infected plants immediately',
            'Disinfect tools with 10% bleach solution or 70% alcohol',
            'Wash hands thoroughly before handling plants',
            'Do not smoke near plants (tobacco can carry virus)',
            'No chemical treatment available'
        ],
        'prevention': 'Use resistant varieties, practice strict sanitation, disinfect tools regularly, avoid tobacco use near plants, and use certified disease-free seeds.'
    },
    'Apple___healthy': {'disease_name': 'Healthy Plant', 'crop': 'Apple', 'status': 'healthy'},
    'Cherry___healthy': {'disease_name': 'Healthy Plant', 'crop': 'Cherry', 'status': 'healthy'},
    'Grape___healthy': {'disease_name': 'Healthy Plant', 'crop': 'Grape', 'status': 'healthy'},
    'Peach___healthy': {'disease_name': 'Healthy Plant', 'crop': 'Peach', 'status': 'healthy'},
    'Pepper,_bell___healthy': {'disease_name': 'Healthy Plant', 'crop': 'Bell Pepper', 'status': 'healthy'},
    'Potato___healthy': {'disease_name': 'Healthy Plant', 'crop': 'Potato', 'status': 'healthy'},
    'Raspberry___healthy': {'disease_name': 'Healthy Plant', 'crop': 'Raspberry', 'status': 'healthy'},
    'Soybean___healthy': {'disease_name': 'Healthy Plant', 'crop': 'Soybean', 'status': 'healthy'},
    'Strawberry___healthy': {'disease_name': 'Healthy Plant', 'crop': 'Strawberry', 'status': 'healthy'},
    'Tomato___healthy': {'disease_name': 'Healthy Plant', 'crop': 'Tomato', 'status': 'healthy'},
    'Blueberry___healthy': {'disease_name': 'Healthy Plant', 'crop': 'Blueberry', 'status': 'healthy'}
}

def calculate_severity(pred_class, confidence=None):
    """
    Calculate disease severity based on disease type and confidence.
    Returns: 'Lower', 'Moderate', or 'Higher'
    """
    # High severity diseases (rapid spread, severe impact)
    high_severity_diseases = [
        'Tomato___Late_blight', 'Potato___Late_blight',
        'Orange___Haunglongbing_(Citrus_greening)',
        'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
        'Grape___Esca_(Black_Measles)'
    ]
    
    # Moderate severity diseases
    moderate_severity_diseases = [
        'Tomato___Early_blight', 'Potato___Early_blight',
        'Apple___Black_rot', 'Grape___Black_rot',
        'Tomato___Bacterial_spot', 'Pepper,_bell___Bacterial_spot',
        'Peach___Bacterial_spot', 'Tomato___Septoria_leaf_spot'
    ]
    
    # Base severity on disease type
    if pred_class in high_severity_diseases:
        base_severity = 'Higher'
    elif pred_class in moderate_severity_diseases:
        base_severity = 'Moderate'
    else:
        base_severity = 'Lower'
    
    # Adjust based on confidence if available
    if confidence is not None:
        if confidence > 0.9:
            # High confidence in detection
            return base_severity
        elif confidence > 0.7:
            # Moderate confidence - might be early stage
            if base_severity == 'Higher':
                return 'Moderate'
            elif base_severity == 'Moderate':
                return 'Lower'
        else:
            # Lower confidence - likely early stage
            return 'Lower'
    
    return base_severity
