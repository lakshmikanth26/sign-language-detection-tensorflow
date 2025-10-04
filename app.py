from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import tensorflow as tf
from tensorflow import keras
import numpy as np
from PIL import Image
import io
import os
import warnings

# Suppress TensorFlow warnings
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
warnings.filterwarnings('ignore')

app = Flask(__name__)
CORS(app)

# Global variables for model and labels
model = None
labels = []

def load_model_and_labels():
    """Load the Keras model and labels at startup"""
    global model, labels
    
    model_path = os.path.join(os.path.dirname(__file__), 'keras', 'keras_model.h5')
    labels_path = os.path.join(os.path.dirname(__file__), 'keras', 'labels.txt')
    
    # Load model - use TF Keras for legacy H5 model compatibility
    try:
        # Import tf_keras which has better H5 compatibility
        try:
            import tf_keras
            model = tf_keras.models.load_model(model_path, compile=False)
            print(f"✓ Model loaded from {model_path} using tf-keras")
        except ImportError:
            # Fallback to standard keras with safe_mode disabled
            print("Loading with TensorFlow Keras...")
            model = tf.keras.models.load_model(
                model_path, 
                compile=False,
                safe_mode=False
            )
            print(f"✓ Model loaded from {model_path}")
    except Exception as e:
        print(f"⚠️  Error loading model: {e}")
        print("This model may have been created with an older TensorFlow version.")
        print("Please try installing TensorFlow 2.13 or earlier.")
        raise
    
    # Load labels
    with open(labels_path, 'r') as f:
        labels = [line.strip() for line in f.readlines()]
    print(f"✓ Labels loaded: {len(labels)} classes")
    print(f"  Classes: {[label.split(' ', 1)[1] if ' ' in label else label for label in labels]}")

def preprocess_image(image_data):
    """Preprocess image for model prediction"""
    # Open image
    img = Image.open(io.BytesIO(image_data))
    
    # Convert to RGB if needed
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    # Resize to model input size (typically 224x224 for Teachable Machine models)
    img = img.resize((224, 224))
    
    # Convert to numpy array and normalize
    img_array = np.array(img, dtype=np.float32)
    
    # Normalize to [0, 1] or [-1, 1] depending on model
    # For Teachable Machine models, typically normalize to [0, 1]
    img_array = img_array / 255.0
    
    # Add batch dimension
    img_array = np.expand_dims(img_array, axis=0)
    
    return img_array

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Handle prediction request"""
    try:
        # Check if image was uploaded
        if 'image' not in request.files:
            return jsonify({'error': 'No image uploaded'}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        # Read image data
        image_data = file.read()
        
        # Preprocess image
        processed_image = preprocess_image(image_data)
        
        # Make prediction
        predictions = model.predict(processed_image, verbose=0)
        
        # Get top prediction
        predicted_class_idx = np.argmax(predictions[0])
        confidence = float(predictions[0][predicted_class_idx])
        
        # Get label (remove the number prefix if present)
        label = labels[predicted_class_idx]
        if ' ' in label:
            label = label.split(' ', 1)[1]
        
        # Get all predictions for reference
        all_predictions = []
        for idx, prob in enumerate(predictions[0]):
            class_label = labels[idx]
            if ' ' in class_label:
                class_label = class_label.split(' ', 1)[1]
            all_predictions.append({
                'label': class_label,
                'confidence': float(prob)
            })
        
        # Sort by confidence
        all_predictions.sort(key=lambda x: x['confidence'], reverse=True)
        
        return jsonify({
            'success': True,
            'prediction': label,
            'confidence': confidence,
            'all_predictions': all_predictions[:3]  # Top 3 predictions
        })
    
    except Exception as e:
        print(f"Error during prediction: {str(e)}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Load model and labels at startup
    load_model_and_labels()
    
    # Run Flask app
    print("\n" + "="*50)
    print("🚀 Starting Sign Language Recognition App")
    print("="*50)
    print("📍 Access the app at: http://127.0.0.1:5001")
    print("="*50 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5001)

