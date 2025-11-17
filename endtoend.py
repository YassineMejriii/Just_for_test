"""
Complete End-to-End Test: Image → Gemini → Database Search → Shop Association → JSON
Tests the full pipeline before exposing as API
"""

import sys
from pathlib import Path
import json

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from core.config import config
from core.database import ProductDatabase
from recognizers.gemini_recognizer import GeminiRecognizer
from core.search_engine import SearchEngine

print("="*60)
print("SHOPLENS COMPLETE PIPELINE TEST")
print("="*60)

# Step 1: Initialize Database
print("\n[1/4] Loading Product Database...")
db = ProductDatabase(
    products_csv=config.products_csv_path,
    shops_csv=config.shops_csv_path
)
print(f"✓ Loaded {len(db.products)} products")
print(f"✓ Loaded {len(db.shops)} shops")

# Step 2: Initialize Recognizer
print("\n[2/4] Initializing Gemini Recognizer...")
recognizer = GeminiRecognizer(
    api_key=config.gemini_api_key,
    model_name="models/gemini-2.0-flash"  # Use working model
)
print("✓ Recognizer ready")

# Step 3: Initialize Search Engine
print("\n[3/4] Initializing Search Engine...")
engine = SearchEngine(recognizer=recognizer, database=db)
print("✓ Search engine ready")

# Step 4: Test Search
print("\n[4/4] Testing Image Search...")
print("-"*60)

test_image = "image.jpg"  # Your Dell laptop image
result = engine.search_by_image(test_image, max_results=5)

print("\n" + "="*60)
print("API RESPONSE (Flutter JSON Format)")
print("="*60)
print(json.dumps(result, indent=2, ensure_ascii=False))

print("\n" + "="*60)
print("DETAILED BREAKDOWN")
print("="*60)

if result["results"]:
    print(f"\n✓ Found {len(result['results'])} matching products:\n")
    
    for i, product in enumerate(result["results"], 1):
        print(f"{i}. {product['name']}")
        print(f"   ID: {product['id']}")
        print(f"   Price: {product['price']} TND")
        print(f"   Image: {product['imageUrl']}")
        
        if product['availableShops']:
            print(f"   Available at {len(product['availableShops'])} shop(s):")
            for shop in product['availableShops']:
                print(f"      • {shop['name']}")
                print(f"        {shop['address']}")
                print(f"        {shop['gmapsUrl']}")
        else:
            print(f"   ⚠️  No shops associated (check shop CSV or association logic)")
        print()
else:
    print("❌ No matching products found")
    print("   Tip: Add products matching the image to your inventory.csv")

print("="*60)
print("✅ PIPELINE TEST COMPLETE")
print("="*60)
