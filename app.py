"""
Face Matching AI Application - Backend Server
Uses DeepFace to find similar faces in a database
"""

import os
import base64
from io import BytesIO
from flask import Flask, request, jsonify, send_from_directory, render_template
from flask_cors import CORS
from deepface import DeepFace
from PIL import Image
import traceback

app = Flask(__name__, static_folder='static', template_folder='static')
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
DATABASE_PATH = os.getenv('FACE_DATABASE_PATH', './database')
MODEL_NAME = 'Facenet'  # Best accuracy-speed tradeoff
DETECTOR_BACKEND = 'opencv'  # Fast detector, can upgrade to 'mtcnn' for better accuracy
DISTANCE_METRIC = 'cosine'

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')

@app.route('/api/search', methods=['POST'])
def search_face():
    """
    Search for similar faces in the database
    Accepts: multipart/form-data with 'image' file
    Returns: JSON with matching faces and confidence scores
    """
    try:
        # Validate request
        if 'image' not in request.files:
            return jsonify({
                'success': False,
                'error': 'No image file provided'
            }), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({
                'success': False,
                'error': 'No file selected'
            }), 400
        
        # Validate file type
        allowed_extensions = {'png', 'jpg', 'jpeg', 'gif'}
        file_ext = file.filename.rsplit('.', 1)[1].lower() if '.' in file.filename else ''
        
        if file_ext not in allowed_extensions:
            return jsonify({
                'success': False,
                'error': f'Invalid file type. Allowed: {", ".join(allowed_extensions)}'
            }), 400
        
        # Save uploaded file temporarily
        temp_path = os.path.join(UPLOAD_FOLDER, 'temp_upload.jpg')
        file.save(temp_path)
        
        # Check if database exists
        if not os.path.exists(DATABASE_PATH):
            return jsonify({
                'success': False,
                'error': f'Database path not found: {DATABASE_PATH}'
            }), 500
        
        # Check if database has images
        db_files = [f for f in os.listdir(DATABASE_PATH) 
                   if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        
        if len(db_files) == 0:
            return jsonify({
                'success': False,
                'error': 'No images found in database. Please add face images to the database folder.'
            }), 500
        
        try:
            # Perform face search using DeepFace
            print(f"Searching for faces in {DATABASE_PATH}...")
            results = DeepFace.find(
                img_path=temp_path,
                db_path=DATABASE_PATH,
                model_name=MODEL_NAME,
                detector_backend=DETECTOR_BACKEND,
                distance_metric=DISTANCE_METRIC,
                enforce_detection=True,
                silent=True
            )
            
            # Process results
            matches = []
            
            if results and len(results) > 0:
                # Get the first face's results (support for multiple faces in query image)
                df = results[0]
                
                # Convert dataframe to list of matches
                for _, row in df.iterrows():
                    # Get image path and convert to base64 for display
                    img_path = row['identity']
                    
                    # Read and encode image
                    try:
                        with Image.open(img_path) as img:
                            # Resize for web display
                            img.thumbnail((300, 300), Image.Resampling.LANCZOS)
                            buffer = BytesIO()
                            img.save(buffer, format='JPEG')
                            img_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
                            
                            matches.append({
                                'image': f'data:image/jpeg;base64,{img_base64}',
                                'filename': os.path.basename(img_path),
                                'confidence': float(row.get('confidence', 0)),
                                'distance': float(row['distance'])
                            })
                    except Exception as e:
                        print(f"Error loading image {img_path}: {e}")
                        continue
            
            # Clean up temporary file
            if os.path.exists(temp_path):
                os.remove(temp_path)
            
            return jsonify({
                'success': True,
                'matches': matches,
                'total_found': len(matches),
                'database_size': len(db_files)
            })
            
        except ValueError as e:
            # No face detected in uploaded image
            error_msg = str(e)
            if 'Face could not be detected' in error_msg:
                return jsonify({
                    'success': False,
                    'error': 'No face detected in the uploaded image. Please upload a clear photo with a visible face.'
                }), 400
            else:
                raise
                
    except Exception as e:
        print(f"Error in search_face: {traceback.format_exc()}")
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500

@app.route('/api/status', methods=['GET'])
def status():
    """Check server and database status"""
    try:
        db_exists = os.path.exists(DATABASE_PATH)
        db_files = []
        
        if db_exists:
            db_files = [f for f in os.listdir(DATABASE_PATH) 
                       if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        
        return jsonify({
            'success': True,
            'database_path': DATABASE_PATH,
            'database_exists': db_exists,
            'image_count': len(db_files),
            'model': MODEL_NAME,
            'detector': DETECTOR_BACKEND
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    print(f"""
    ╔══════════════════════════════════════════════════════╗
    ║     Face Matching AI Application - Server           ║
    ╚══════════════════════════════════════════════════════╝
    
    🚀 Server starting...
    📁 Database path: {DATABASE_PATH}
    🤖 Model: {MODEL_NAME}
    🔍 Detector: {DETECTOR_BACKEND}
    
    💡 To change database path, set environment variable:
       export FACE_DATABASE_PATH="/path/to/your/database"
    
    🌐 Open http://localhost:5001 in your browser
    ══════════════════════════════════════════════════════
    """)
    
    app.run(debug=True, host='0.0.0.0', port=5001)
