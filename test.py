"""
Test configuration and models
"""

from core.config import config
from models.product import Product, Shop
from utils.logger import setup_logger

logger = setup_logger(__name__)

def test_configuration():
    """Test configuration loading."""
    print("="*60)
    print("TESTING CONFIGURATION")
    print("="*60)
    
    print(f"App Name: {config.app_name}")
    print(f"Version: {config.app_version}")
    print(f"Debug Mode: {config.debug}")
    print(f"Primary Recognizer: {config.primary_recognizer}")
    print(f"Products CSV: {config.products_csv_path}")
    print(f"Max Results: {config.max_search_results}")
    print(f"Gemini Model: {config.gemini_model}")
    
    if config.gemini_api_key:
        print(f"✓ Gemini API Key: {config.gemini_api_key[:20]}...")
    else:
        print("⚠️  Gemini API Key not found")
    
    print(f"\n{config}")


def test_models():
    """Test data models."""
    print("\n" + "="*60)
    print("TESTING DATA MODELS")
    print("="*60)
    
    # Create a shop
    shop1 = Shop(
        name="Nike Store Tunisia Mall",
        address="Tunisia Mall, Berges du Lac, Tunis",
        gmaps_url="https://maps.google.com/?q=Nike+Store+Tunisia+Mall",
        phone="+216 71 123 456"
    )
    
    shop2 = Shop(
        name="Footlocker Tunis City",
        address="Tunis City Shopping Center, Ariana",
        gmaps_url="https://maps.google.com/?q=Footlocker+Tunis+City"
    )
    
    # Create a product
    product = Product(
        id="prod_001",
        name="Nike Air Force 1 Low White",
        image_url="https://example.com/airforce1.jpg",
        price=420.00,
        brand="Nike",
        category="Footwear",
        description="Classic white leather sneakers"
    )
    
    product.add_shop(shop1)
    product.add_shop(shop2)
    
    print(f"\n{product}")
    print(f"\nMatches 'Nike': {product.matches_keywords(['Nike'])}")
    print(f"Matches 'Adidas': {product.matches_keywords(['Adidas'])}")
    
    print("\n" + "-"*60)
    print("JSON Output (for Flutter API):")
    print("-"*60)
    
    import json
    print(json.dumps(product.to_dict(), indent=2))


if __name__ == "__main__":
    test_configuration()
    test_models()
