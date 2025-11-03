import os
import shutil
from PIL import Image
import uuid

class DatasetManager:
    def __init__(self, dataset_path="dataset"):
        self.dataset_path = dataset_path
        self.disease_classes = [
            'Apple___Cedar_apple_rust', 'Apple___Black_rot', 'Apple___Apple_scab', 'Apple___healthy',
            'Pear___Rust', 'Pear___healthy',
            'Cherry___Powdery_mildew', 'Cherry___healthy',
            'Grape___Black_rot', 'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 'Grape___healthy',
            'Orange___Haunglongbing_(Citrus_greening)',
            'Peach___Bacterial_spot', 'Peach___healthy',
            'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy',
            'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy',
            'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew',
            'Strawberry___Leaf_scorch', 'Strawberry___healthy',
            'Tomato___Bacterial_spot', 'Tomato___Early_blight', 'Tomato___Late_blight',
            'Tomato___Leaf_Mold', 'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites Two-spotted_spider_mite',
            'Tomato___Target_Spot', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus', 'Tomato___healthy',
            'Stone_Fruit___Rust', 'Blueberry___healthy'
        ]
        self.setup_directories()
    
    def setup_directories(self):
        """Create dataset directory structure"""
        splits = ['train', 'validation', 'test']
        
        for split in splits:
            split_path = os.path.join(self.dataset_path, split)
            os.makedirs(split_path, exist_ok=True)
            
            for disease_class in self.disease_classes:
                class_path = os.path.join(split_path, disease_class)
                os.makedirs(class_path, exist_ok=True)
    
    def add_image(self, image_path, disease_class, split='train'):
        """Add an image to the dataset"""
        if disease_class not in self.disease_classes:
            print(f"Error: {disease_class} is not a valid disease class")
            return False
        
        if split not in ['train', 'validation', 'test']:
            print(f"Error: {split} is not a valid split")
            return False
        
        try:
            # Validate image
            img = Image.open(image_path)
            img.verify()
            
            # Generate unique filename
            file_ext = os.path.splitext(image_path)[1]
            new_filename = f"{disease_class}_{uuid.uuid4().hex[:8]}{file_ext}"
            
            # Destination path
            dest_path = os.path.join(self.dataset_path, split, disease_class, new_filename)
            
            # Copy image
            shutil.copy2(image_path, dest_path)
            print(f"Added {new_filename} to {split}/{disease_class}")
            return True
            
        except Exception as e:
            print(f"Error adding image: {e}")
            return False
    
    def get_dataset_stats(self):
        """Get statistics about the dataset"""
        stats = {}
        total_images = 0
        
        for split in ['train', 'validation', 'test']:
            stats[split] = {}
            split_total = 0
            
            for disease_class in self.disease_classes:
                class_path = os.path.join(self.dataset_path, split, disease_class)
                if os.path.exists(class_path):
                    count = len([f for f in os.listdir(class_path) 
                               if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
                    stats[split][disease_class] = count
                    split_total += count
                else:
                    stats[split][disease_class] = 0
            
            stats[split]['total'] = split_total
            total_images += split_total
        
        stats['total_images'] = total_images
        return stats
    
    def print_stats(self):
        """Print dataset statistics"""
        stats = self.get_dataset_stats()
        
        print("\n=== DATASET STATISTICS ===")
        print(f"Total Images: {stats['total_images']}")
        print()
        
        for split in ['train', 'validation', 'test']:
            print(f"{split.upper()} SET: {stats[split]['total']} images")
            
            # Show classes with images
            classes_with_images = [(cls, count) for cls, count in stats[split].items() 
                                 if cls != 'total' and count > 0]
            
            if classes_with_images:
                print("  Classes with images:")
                for cls, count in sorted(classes_with_images, key=lambda x: x[1], reverse=True):
                    print(f"    {cls}: {count}")
            else:
                print("  No images yet")
            print()

def main():
    """Interactive dataset management"""
    dm = DatasetManager()
    
    while True:
        print("\n=== DATASET MANAGER ===")
        print("1. Add image to dataset")
        print("2. View dataset statistics") 
        print("3. List disease classes")
        print("4. Setup directories")
        print("5. Exit")
        
        choice = input("\nEnter choice (1-5): ").strip()
        
        if choice == '1':
            image_path = input("Enter image path: ").strip()
            if not os.path.exists(image_path):
                print("Error: Image file not found")
                continue
            
            print("\nAvailable disease classes:")
            for i, cls in enumerate(dm.disease_classes, 1):
                print(f"{i:2d}. {cls}")
            
            try:
                cls_idx = int(input("\nEnter class number: ")) - 1
                if 0 <= cls_idx < len(dm.disease_classes):
                    disease_class = dm.disease_classes[cls_idx]
                else:
                    print("Invalid class number")
                    continue
            except ValueError:
                print("Invalid input")
                continue
            
            split = input("Enter split (train/validation/test) [train]: ").strip() or 'train'
            
            dm.add_image(image_path, disease_class, split)
        
        elif choice == '2':
            dm.print_stats()
        
        elif choice == '3':
            print("\nSupported Disease Classes:")
            for i, cls in enumerate(dm.disease_classes, 1):
                print(f"{i:2d}. {cls}")
        
        elif choice == '4':
            dm.setup_directories()
            print("Dataset directories created successfully!")
        
        elif choice == '5':
            break
        
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()