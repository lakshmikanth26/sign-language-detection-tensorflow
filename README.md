# 🤟 Sign Language Detection with TensorFlow

A Flask web application for real-time sign language recognition using a pre-trained TensorFlow/Keras model.

## 📋 Features

- **Webcam Capture**: Real-time sign language detection using your webcam
- **Image Upload**: Upload images for sign language prediction
- **Modern UI**: Beautiful, responsive interface with Bootstrap
- **Top Predictions**: View the top 3 predictions with confidence scores
- **Easy Setup**: One-command setup and launch with `start.py`

## 🗂️ Project Structure

```
/
├── app.py                # Main Flask application
├── start.py              # Setup & run helper script
├── requirements.txt      # Python dependencies
├── /static
│    └── style.css        # Custom CSS styling
├── /templates
│    └── index.html       # Main web interface
└── /keras
     ├── keras_model.h5   # Pre-trained TensorFlow model
     └── labels.txt       # Sign language labels
```

## 🚀 Quick Start

### Option 1: Using start.py (Recommended)

Simply run the start script:

```bash
python start.py
```

This will automatically:
- Create a virtual environment (if not exists)
- Install all dependencies
- Start the Flask server
- Open the app in your default browser at `http://127.0.0.1:5000`

### Option 2: Manual Setup

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
   - **macOS/Linux**: `source venv/bin/activate`
   - **Windows**: `venv\Scripts\activate`

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the Flask app:
```bash
python app.py
```

5. Open your browser and navigate to `http://127.0.0.1:5000`

## 📦 Dependencies

- Flask 3.0.0
- flask-cors 4.0.0
- TensorFlow 2.15.0
- Pillow 10.1.0
- NumPy 1.24.3
- OpenCV 4.8.1.78

## 🎯 Sign Language Classes

The model recognizes the following sign language gestures:

1. Hello
2. Heart
3. Friendship goals
4. Directions
5. Hand Signs
6. Strength
7. Thumbs up
8. Rocks
9. Shuterstock

## 🖥️ Usage

### Webcam Mode
1. Click "Start Webcam" to enable your camera
2. Position your hand sign in front of the camera
3. Click "Capture & Predict" to analyze the sign
4. View the prediction results with confidence scores

### Upload Mode
1. Click the upload area or drag and drop an image
2. Click "Predict Sign" to analyze the image
3. View the prediction results with confidence scores

## 🛠️ Technical Details

### Model
- **Type**: TensorFlow/Keras pre-trained model
- **Input Size**: 224x224 RGB images
- **Preprocessing**: Normalization to [0, 1] range
- **Output**: Probability distribution across sign language classes

### API Endpoint

**POST** `/predict`
- **Content-Type**: `multipart/form-data`
- **Parameter**: `image` (file)
- **Response**: JSON with prediction results

```json
{
  "success": true,
  "prediction": "Heart",
  "confidence": 0.95,
  "all_predictions": [
    {"label": "Heart", "confidence": 0.95},
    {"label": "Hello", "confidence": 0.03},
    {"label": "Thumbs up", "confidence": 0.01}
  ]
}
```

## 🎨 UI Features

- Gradient background design
- Responsive layout for mobile and desktop
- Drag-and-drop image upload
- Live webcam preview
- Animated result display
- Progress bars for prediction confidence
- Bootstrap integration

## 🔧 Troubleshooting

### Webcam not working
- Ensure your browser has permission to access the camera
- Try using HTTPS or localhost
- Check if another application is using the camera

### Model loading errors
- Verify `keras_model.h5` exists in the `keras/` directory
- Ensure TensorFlow is properly installed
- Check that the model file is not corrupted

### Installation errors
- Ensure Python 3.8+ is installed
- Try upgrading pip: `pip install --upgrade pip`
- On macOS, you may need to install additional dependencies for TensorFlow

## 📝 License

MIT License

## 👨‍💻 Development

To modify the model or labels:
1. Replace `keras/keras_model.h5` with your trained model
2. Update `keras/labels.txt` with your class labels
3. Ensure the model input size matches the preprocessing in `app.py`

## 🙏 Acknowledgments

Built with Flask, TensorFlow, and Bootstrap for modern sign language recognition.
