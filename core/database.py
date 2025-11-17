"""
ShopLens Backend - Database Layer
Loads products and shops from CSV, enables keyword search
"""

import csv
from typing import List, Dict, Optional
from models.product import Product, Shop
from utils.logger import setup_logger
from pathlib import Path

logger = setup_logger(__name__)

class ProductDatabase:
    def __init__(self, products_csv: str, shops_csv: Optional[str] = None):
        self.products_csv = Path(products_csv)
        self.shops_csv = Path(shops_csv) if shops_csv else None
        self.products: Dict[str, Product] = {}
        self.shops: Dict[str, Shop] = {}
        self._load_products()
        if self.shops_csv and self.shops_csv.exists():
            self._load_shops()
            self._associate_shops()
        else:
            logger.info("No shops CSV found, skipping shop association.")

    def _load_products(self):
        if not self.products_csv.exists():
            logger.warning(f"No products CSV found at {self.products_csv}")
            return
        with self.products_csv.open(encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                prod = Product(
                    id=row.get("id", ""),
                    name=row.get("name", ""),
                    image_url=row.get("image_url", ""),
                    price=float(row.get("price", 0)),
                    brand=row.get("brand", ""),
                    category=row.get("category", ""),
                    description=row.get("description", "")
                )
                self.products[prod.id] = prod
        logger.info(f"Loaded {len(self.products)} products.")

    def _load_shops(self):
        if not self.shops_csv or not self.shops_csv.exists():
            logger.warning(f"No shops CSV found at {self.shops_csv}")
            return
        with self.shops_csv.open(encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                shop = Shop(
                    name=row.get("name", ""),
                    address=row.get("address", ""),
                    gmaps_url=row.get("gmaps_url", "")
                )
                self.shops[shop.name] = shop
        logger.info(f"Loaded {len(self.shops)} shops.")

    def _associate_shops(self):
        """
        Associate shops with products.
        Logic: Match if shop name contains brand/category OR product name contains shop name
        """
        for prod in self.products.values():
            for shop in self.shops.values():
                # Match by brand
                if prod.brand and prod.brand.lower() in shop.name.lower():
                    prod.add_shop(shop)
                # Match by product name
                elif shop.name.lower().split()[0] in prod.name.lower():  # First word of shop name
                    prod.add_shop(shop)
                # Match by category (e.g., "Electronics" shops with Electronics products)
                elif prod.category and prod.category.lower() in shop.name.lower():
                    prod.add_shop(shop)


    def search(self, keywords: List[str], max_results: int = 10) -> List[Product]:
        """Return products matching the given keywords (by name, brand, category, description)."""
        matches = []
        for prod in self.products.values():
            if prod.matches_keywords(keywords):
                matches.append(prod)
            if len(matches) >= max_results:
                break
        logger.info(f"Search found {len(matches)} results for keywords: {keywords}")
        return matches

    def get_product(self, prod_id: str) -> Optional[Product]:
        return self.products.get(prod_id)
