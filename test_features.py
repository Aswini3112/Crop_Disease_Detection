"""
Test script to verify the new disease detection features
"""
from disease_database import disease_info, calculate_severity

def test_disease_info():
    """Test that disease information is properly structured"""
    print("=" * 60)
    print("TESTING DISEASE DATABASE")
    print("=" * 60)
    
    # Test a few diseases
    test_diseases = [
        'Tomato___Late_blight',
        'Apple___Apple_scab',
        'Potato___Early_blight',
        'Tomato___healthy'
    ]
    
    for disease in test_diseases:
        print(f"\n📋 Testing: {disease}")
        info = disease_info.get(disease, {})
        
        if info.get('status') == 'healthy':
            print(f"   ✓ Status: Healthy")
            print(f"   ✓ Crop: {info.get('crop', 'N/A')}")
        else:
            print(f"   ✓ Disease Name: {info.get('disease_name', 'N/A')}")
            print(f"   ✓ Crop: {info.get('crop', 'N/A')}")
            print(f"   ✓ Symptoms: {info.get('symptoms', 'N/A')[:80]}...")
            print(f"   ✓ Cause: {info.get('cause', 'N/A')[:80]}...")
            print(f"   ✓ Treatment Steps: {len(info.get('treatment', []))}")
            print(f"   ✓ Prevention: {info.get('prevention', 'N/A')[:80]}...")

def test_severity_calculation():
    """Test severity calculation"""
    print("\n" + "=" * 60)
    print("TESTING SEVERITY CALCULATION")
    print("=" * 60)
    
    test_cases = [
        ('Tomato___Late_blight', 0.95, 'Higher'),
        ('Tomato___Early_blight', 0.85, 'Moderate'),
        ('Apple___Apple_scab', 0.75, 'Lower'),
        ('Potato___Late_blight', 0.60, 'Lower'),  # Low confidence = early stage
    ]
    
    for disease, confidence, expected in test_cases:
        severity = calculate_severity(disease, confidence)
        status = "✓" if severity == expected else "✗"
        print(f"\n{status} {disease}")
        print(f"   Confidence: {confidence:.2f}")
        print(f"   Expected: {expected}, Got: {severity}")

def test_database_completeness():
    """Test that all diseases have required fields"""
    print("\n" + "=" * 60)
    print("TESTING DATABASE COMPLETENESS")
    print("=" * 60)
    
    required_fields_diseased = ['disease_name', 'crop', 'symptoms', 'cause', 'treatment', 'prevention']
    required_fields_healthy = ['disease_name', 'crop', 'status']
    
    issues = []
    
    for disease_key, info in disease_info.items():
        if info.get('status') == 'healthy':
            # Check healthy plant fields
            for field in required_fields_healthy:
                if field not in info:
                    issues.append(f"{disease_key}: Missing '{field}'")
        else:
            # Check diseased plant fields
            for field in required_fields_diseased:
                if field not in info:
                    issues.append(f"{disease_key}: Missing '{field}'")
    
    if issues:
        print("\n❌ Found issues:")
        for issue in issues:
            print(f"   - {issue}")
    else:
        print("\n✓ All diseases have complete information!")
        print(f"✓ Total diseases in database: {len(disease_info)}")
        
        # Count by status
        diseased = sum(1 for info in disease_info.values() if info.get('status') != 'healthy')
        healthy = len(disease_info) - diseased
        print(f"✓ Diseased entries: {diseased}")
        print(f"✓ Healthy entries: {healthy}")

if __name__ == '__main__':
    test_disease_info()
    test_severity_calculation()
    test_database_completeness()
    
    print("\n" + "=" * 60)
    print("✅ ALL TESTS COMPLETED")
    print("=" * 60)
