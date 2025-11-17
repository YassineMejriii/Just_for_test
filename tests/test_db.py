"""
Test the ProductDatabase
"""

import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from core.database import ProductDatabase

# Run test
db = ProductDatabase(
    products_csv="data/database/inventory.csv",
    shops_csv="data/database/shops.csv"
)

print("="*60)
print("TESTING DATABASE")
print("="*60)

results = db.search(["Nike", "White"], max_results=2)
print(f"\nFound {len(results)} products matching 'Nike' and 'White':")
for prod in results:
    print(f"\n{prod}")
    import json
    print(json.dumps(prod.to_dict(), indent=2))
