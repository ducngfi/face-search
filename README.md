# Face Matcher AI 🎭

A beautiful, modern web application that uses AI to find similar faces in an image database. Built with DeepFace and Flask.

![Face Matcher AI](https://img.shields.io/badge/AI-Face%20Recognition-6366f1)
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/flask-2.0+-green.svg)

## Features

✨ **Modern UI** - Beautiful glassmorphism design with smooth animations  
🤖 **AI-Powered** - Uses state-of-the-art DeepFace library with FaceNet model  
📸 **Drag & Drop** - Easy image upload with preview  
⚡ **Fast Search** - Efficient face matching with confidence scores  
📊 **Visual Results** - See all matches with confidence percentages  
🎨 **Responsive** - Works perfectly on desktop and mobile  

## Quick Start

### 1. Installation

```bash
cd /Users/duc/Code/deepface/face-app

# Install dependencies
pip install -r requirements.txt
```

### 2. Set Up Your Face Database

Create a folder with face images:

```bash
# Option A: Use the sample database folder
mkdir -p database
# Add your face images (JPG, PNG) to the database folder

# Option B: Use your existing database
export FACE_DATABASE_PATH="/path/to/your/face/images"
```

**Database Requirements:**
- Images should contain clear, front-facing faces
- Supported formats: JPG, PNG, JPEG, GIF
- No specific folder structure required
- First run will create a `.pkl` cache file for faster searches

### 3. Run the Application

```bash
python app.py
```

The server will start at `http://localhost:5000`

You should see:
```
╔══════════════════════════════════════════════════════╗
║     Face Matching AI Application - Server           ║
╚══════════════════════════════════════════════════════╝

🚀 Server starting...
📁 Database path: ./database
🤖 Model: Facenet
🔍 Detector: opencv

💡 To change database path, set environment variable:
   export FACE_DATABASE_PATH="/path/to/your/database"

🌐 Open http://localhost:5000 in your browser
══════════════════════════════════════════════════════
```

### 4. Use the Application

1. **Open your browser** to `http://localhost:5000`
2. **Upload a face image** by dragging & dropping or clicking to browse
3. **Click "Search for Matches"** to find similar faces
4. **View results** with confidence scores

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `FACE_DATABASE_PATH` | Path to your face image database | `./database` |

### Customization

You can modify these settings in `app.py`:

```python
MODEL_NAME = 'Facenet'           # Options: VGG-Face, Facenet, Facenet512, ArcFace, etc.
DETECTOR_BACKEND = 'opencv'       # Options: opencv, mtcnn, retinaface, etc.
DISTANCE_METRIC = 'cosine'        # Options: cosine, euclidean, euclidean_l2
```

**Model Recommendations:**
- `Facenet` - Best balance of speed and accuracy (recommended)
- `Facenet512` - Higher accuracy, slower
- `VGG-Face` - Fast but less accurate
- `ArcFace` - Very accurate, moderate speed

**Detector Recommendations:**
- `opencv` - Fast, good for most cases (default)
- `mtcnn` - More accurate face detection, slower
- `retinaface` - Best accuracy, slowest

## API Documentation

### `POST /api/search`

Search for matching faces in the database.

**Request:**
- Method: `POST`
- Content-Type: `multipart/form-data`
- Body: `image` (file)

**Response:**
```json
{
  "success": true,
  "matches": [
    {
      "image": "data:image/jpeg;base64,...",
      "filename": "person1.jpg",
      "confidence": 98.5,
      "distance": 0.15
    }
  ],
  "total_found": 5,
  "database_size": 100
}
```

### `GET /api/status`

Check server and database status.

**Response:**
```json
{
  "success": true,
  "database_path": "./database",
  "database_exists": true,
  "image_count": 100,
  "model": "Facenet",
  "detector": "opencv"
}
```

## How It Works

1. **Upload** - User uploads a face image
2. **Detection** - DeepFace detects and extracts the face from the image
3. **Embedding** - The face is converted to a 128-dimensional vector (embedding)
4. **Search** - The embedding is compared with all faces in the database
5. **Results** - Matches above the threshold are returned with confidence scores

### Face Recognition Pipeline

```
Input Image → Face Detection → Face Alignment → Embedding Extraction → 
Distance Calculation → Threshold Filtering → Results
```

## Troubleshooting

### "No face detected in the uploaded image"
- Ensure the image contains a clear, visible face
- Face should be front-facing and well-lit
- Try using a different image or adjusting lighting

### "No images found in database"
- Add face images to the `database` folder
- Ensure images are in supported formats (JPG, PNG, JPEG, GIF)
- Check the `FACE_DATABASE_PATH` environment variable

### "Server error" or crashes
- Check that all dependencies are installed: `pip install -r requirements.txt`
- Ensure you have enough RAM (especially for large databases)
- Try using a lighter model like `VGG-Face`

### Slow performance
- Use `opencv` detector instead of `mtcnn`
- Use `Facenet` model instead of `Facenet512`
- Optimize your database (remove duplicates, resize large images)

## Performance

- **Small database** (<100 images): ~1-2 seconds per search
- **Medium database** (100-1000 images): ~3-5 seconds per search
- **Large database** (>1000 images): Consider using vector databases

After the first search, DeepFace caches the database embeddings in a `.pkl` file, making subsequent searches much faster.

## Technology Stack

- **Backend:** Flask (Python)
- **AI/ML:** DeepFace, TensorFlow, OpenCV
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Face Recognition Model:** FaceNet
- **Face Detection:** OpenCV

## Credits

Built with:
- [DeepFace](https://github.com/serengil/deepface) - Face recognition library
- [Flask](https://flask.palletsprojects.com/) - Web framework
- [TensorFlow](https://www.tensorflow.org/) - Machine learning platform

## License

MIT License - feel free to use this project for personal or commercial purposes.

## Support

For issues or questions, please check:
- DeepFace documentation: https://github.com/serengil/deepface
- Flask documentation: https://flask.palletsprojects.com/

---

**Made with ❤️ using DeepFace and Flask**
