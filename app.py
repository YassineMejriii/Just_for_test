"""
ShopLens API — Flask HTTP Server
"""
import os
import tempfile
from flask import Flask, request, jsonify
from flask_cors import CORS
from core.config import config
from core.database import ProductDatabase
from recognizers.gemini_recognizer import GeminiRecognizer
from core.search_engine import SearchEngine

app = Flask(__name__)
CORS(app)

# Initialize components
db = ProductDatabase(
    products_csv=config.products_csv_path,
    shops_csv=config.shops_csv_path
)

recognizer = GeminiRecognizer(
    api_key=config.gemini_api_key,
    model_name=config.gemini_model
)

engine = SearchEngine(recognizer=recognizer, database=db)

@app.route("/api/search", methods=["POST"])
def api_search():
    """
    POST /api/search
    Accepts: multipart/form-data with "image"
    Returns: Flutter contract JSON (products + shops)
    """
    if 'image' not in request.files:
        return jsonify({"error": "No image file provided"}), 400
    
    file = request.files['image']
    
    # Create temp file (but don't auto-delete)
    temp_fd, image_path = tempfile.mkstemp(suffix='.jpg')
    
    try:
        # Close the file descriptor immediately
        os.close(temp_fd)
        
        # Save uploaded file
        file.save(image_path)
        
        # Run recognition + search
        results = engine.search_by_image(image_path)
        
        return jsonify(results)
    
    except Exception as e:
        return jsonify({"error": str(e), "results": []}), 500
    
    finally:
        # Clean up temp file
        try:
            os.remove(image_path)
        except:
            pass  # Ignore if already deleted

@app.route("/", methods=["GET"])
def home():
    return jsonify({"msg": "ShopLens API is running"}), 200

if __name__ == "__main__":
    app.run(
        host=config.get("app.host", "0.0.0.0"),
        port=config.get("app.port", 5000),
        debug=config.debug
    )
