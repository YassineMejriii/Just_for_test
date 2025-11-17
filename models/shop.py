"""
ShopLens Backend - Data Models
Defines Product and Shop data structures
"""

from dataclasses import dataclass, asdict, field
from typing import List, Dict, Optional


@dataclass
class Shop:
    """
    Represents a physical store location.
    """
    name: str
    address: str
    gmaps_url: str
    phone: Optional[str] = None
    hours: Optional[str] = None
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON serialization."""
        return {
            "name": self.name,
            "address": self.address,
            "gmapsUrl": self.gmaps_url
        }


@dataclass
class Product:
    """
    Represents a product in the database.
    """
    id: str
    name: str
    image_url: str
    price: float
    brand: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    available_shops: List[Shop] = field(default_factory=list)
    
    
    def to_dict(self) -> Dict:
        """
        Convert to dictionary matching Flutter API contract.
        
        Returns:
            Dictionary in the format:
            {
                "id": "prod_123",
                "name": "Nike Air Force 1",
                "imageUrl": "https://...",
                "price": 420.00,
                "availableShops": [...]
            }
        """
        return {
            "id": self.id,
            "name": self.name,
            "imageUrl": self.image_url,
            "price": self.price,
            "availableShops": [shop.to_dict() for shop in self.available_shops]
        }
    
    
    def add_shop(self, shop: Shop):
        """Add a shop to available shops list."""
        self.available_shops.append(shop)
    
    
    def matches_keywords(self, keywords: List[str]) -> bool:
        """
        Check if product matches any of the given keywords.
        
        Args:
            keywords: List of search keywords
        
        Returns:
            True if any keyword matches product name, brand, or description
        """
        searchable_text = " ".join([
            self.name.lower(),
            self.brand.lower() if self.brand else "",
            self.category.lower() if self.category else "",
            self.description.lower() if self.description else ""
        ])
        
        return any(keyword.lower() in searchable_text for keyword in keywords)
    
    
    def __str__(self) -> str:
        """String representation."""
        return f"Product(id={self.id}, name={self.name}, price={self.price} TND)"
