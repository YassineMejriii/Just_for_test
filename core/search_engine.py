"""
ShopLens - Search Engine
Coordinates recognition and database search
"""

from typing import List, Dict
from core.database import ProductDatabase
from recognizers.gemini_recognizer import GeminiRecognizer
from models.product import Product
from utils.logger import setup_logger

logger = setup_logger(__name__)


class SearchEngine:
    """
    Main search engine that coordinates recognition and database search
    """
    
    def __init__(self, recognizer: GeminiRecognizer, database: ProductDatabase):
        """
        Initialize search engine.
        
        Args:
            recognizer: Gemini recognizer instance
            database: Product database instance
        """
        self.recognizer = recognizer
        self.database = database
        logger.info("✓ Search engine initialized")
    
    
    def search_by_image(self, image_path: str, max_results: int = 10) -> Dict:
        """
        Search for products by image.
        
        Args:
            image_path: Path to product image
            max_results: Maximum results to return
            
        Returns:
            Dictionary matching Flutter API contract:
            {
                "results": [
                    {
                        "id": "prod_001",
                        "name": "Nike Air Force 1",
                        "imageUrl": "https://...",
                        "price": 420.0,
                        "availableShops": [...]
                    }
                ]
            }
        """
        logger.info(f"Starting image search: {image_path}")
        
        # Step 1: Recognize product with Gemini
        product_info = self.recognizer.recognize(image_path)
        
        if not product_info:
            logger.warning("Product recognition failed")
            return {"results": []}
        
        # Step 2: Extract search keywords
        keywords = product_info.get("search_keywords", [])
        
        # Also add brand and model if present
        if product_info.get("brand") and product_info["brand"].lower() != "unknown":
            keywords.insert(0, product_info["brand"])
        
        if product_info.get("model"):
            keywords.insert(1, product_info["model"])
        
        logger.info(f"Searching with keywords: {keywords[:5]}")
        
        # Step 3: Search database
        products = self.database.search(keywords, max_results=max_results)
        
        # Step 4: Format response per API contract
        response = {
            "results": [product.to_dict() for product in products]
        }
        
        logger.info(f"✓ Search complete: {len(products)} results")
        return response
