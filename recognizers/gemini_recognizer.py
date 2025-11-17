"""
ShopLens - Gemini Vision Recognizer
Uses Google Gemini API to recognize products from images
"""

import os
import json
import google.generativeai as genai
from PIL import Image
from typing import Dict, Optional
from utils.logger import setup_logger

logger = setup_logger(__name__)


class GeminiRecognizer:
    """
    Product recognition using Gemini Vision API
    """
    
    def __init__(self, api_key: str, model_name: str = "models/gemini-2.0-flash"):
        """
        Initialize Gemini recognizer.
        
        Args:
            api_key: Gemini API key
            model_name: Model to use
        """
        if not api_key:
            raise ValueError("Gemini API key is required")
        
        # Configure API key: prefer genai.configure if available, otherwise set env var
        _configure = getattr(genai, "configure", None)
        if callable(_configure):
            _configure(api_key=api_key)
        else:
            os.environ["GOOGLE_API_KEY"] = api_key

        self.model = genai.GenerativeModel(model_name)
        logger.info(f"✓ Gemini recognizer initialized with model: {model_name}")
    
    
    def recognize(self, image_path: str) -> Optional[Dict]:
        """
        Recognize product from image.
        
        Args:
            image_path: Path to product image
            
        Returns:
            Dictionary with product info:
            {
                "product_type": "sneakers",
                "brand": "Nike",
                "model": "Air Force 1",
                "color": "white",
                "category": "Footwear",
                "description": "White leather sneakers",
                "search_keywords": ["Nike", "Air Force 1", "white", "sneakers"]
            }
        """
        try:
            # Load image
            img = Image.open(image_path)
            logger.info(f"Processing image: {image_path}")
            
            # Craft prompt
            prompt = """
            Analyze this product image and extract detailed information.
            
            Return ONLY valid JSON with these fields:
            {
                "product_type": "type of product (e.g., sneakers, laptop, t-shirt)",
                "brand": "brand name if visible, otherwise unknown",
                "model": "specific model name if identifiable",
                "color": "primary color",
                "category": "category (Footwear/Electronics/Clothing/Accessories)",
                "description": "brief 1-sentence description",
                "search_keywords": ["5-7 keywords for searching similar products"]
            }
            
            Return ONLY the JSON, no markdown formatting.
            """
            
            # Generate response
            response = self.model.generate_content([prompt, img])
            
            # Parse JSON
            text = response.text.strip()
            
            # Remove markdown code blocks if present
            if text.startswith("```"):
                text = text[7:]
            if text.startswith("```"):
                text = text[3:]
            if text.endswith("```"):
                text = text[:-3]
            
            product_info = json.loads(text.strip())
            
            logger.info(f"✓ Product recognized: {product_info.get('brand')} {product_info.get('model')}")
            return product_info
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse Gemini response as JSON: {e}")
            logger.error(f"Raw response: {response.text}")
            return None
        except Exception as e:
            logger.error(f"Product recognition failed: {e}")
            return None
