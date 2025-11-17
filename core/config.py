"""
ShopLens Backend - Configuration Loader
Loads settings from config.yaml and environment variables
"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from dotenv import load_dotenv
from utils.logger import setup_logger

logger = setup_logger(__name__)


class Config:
    """
    Application configuration manager.
    Loads from config.yaml and .env files.
    """
    
    def __init__(self, config_path: str = "config.yaml"):
        """
        Initialize configuration.
        
        Args:
            config_path: Path to config.yaml file
        """
        # Load environment variables from .env
        env_path = Path(__file__).parent.parent / ".env"
        load_dotenv(env_path)

        logger.info("✓ Environment variables loaded from .env")
        
        # Load YAML configuration
        self.config_data = self._load_yaml_config(config_path)
        logger.info(f"✓ Configuration loaded from {config_path}")
        
        # Validate critical settings
        self._validate_config()
    
    
    def _load_yaml_config(self, config_path: str) -> Dict[str, Any]:
        """Load configuration from YAML file."""
        config_file = Path(config_path)
        
        if not config_file.exists():
            logger.error(f"✗ Configuration file not found: {config_path}")
            raise FileNotFoundError(f"Configuration file not found: {config_path}")
        
        with open(config_file, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)
        
        return config
    
    
    def _validate_config(self):
        """Validate critical configuration settings."""
        # Check if Gemini API key is set
        gemini_key = os.getenv('GEMINI_API_KEY')
        if not gemini_key:
            logger.warning("⚠️  GEMINI_API_KEY not found in environment")
        else:
            logger.info(f"✓ Gemini API key loaded: {gemini_key[:20]}...")
        
        # Validate required sections
        required_sections = ['app', 'recognizer', 'database']
        for section in required_sections:
            if section not in self.config_data:
                logger.error(f"✗ Missing required config section: {section}")
                raise ValueError(f"Missing required config section: {section}")
    
    
    def get(self, key_path: str, default: Any = None) -> Any:
        """
        Get configuration value using dot notation.
        
        Args:
            key_path: Dot-separated path (e.g., "app.name" or "recognizer.primary")
            default: Default value if key not found
        
        Returns:
            Configuration value or default
        
        Examples:
            config.get("app.name")  # Returns "ShopLens"
            config.get("recognizer.primary")  # Returns "gemini"
        """
        keys = key_path.split('.')
        value = self.config_data
        
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        
        return value
    
    
    def get_env(self, key: str, default: str = "") -> str:
        """
        Get environment variable.
        
        Args:
            key: Environment variable name
            default: Default value if not found
        
        Returns:
            Environment variable value
        """
        return os.getenv(key, default)
    
    
    @property
    def app_name(self) -> str:
        """Application name."""
        return self.get("app.name", "ShopLens")
    
    
    @property
    def app_version(self) -> str:
        """Application version."""
        return self.get("app.version", "1.0.0")
    
    
    @property
    def debug(self) -> bool:
        """Debug mode."""
        return self.get("app.debug", False)
    
    
    @property
    def primary_recognizer(self) -> str:
        """Primary recognizer mode (gemini, resnet, etc.)."""
        return self.get("recognizer.primary", "gemini")
    
    
    @property
    def fallback_recognizer(self) -> str:
        """Fallback recognizer mode."""
        return self.get("recognizer.fallback", "resnet")
    
    
    @property
    def gemini_api_key(self) -> str:
        key = self.get_env("GEMINI_API_KEY")
        if not key:
            raise ValueError("❌ GEMINI_API_KEY is missing! Add it to your .env file.")
        return key
    
    
    @property
    def gemini_model(self) -> str:
        """Gemini model name."""
        return self.get("gemini.model", "gemini-2.0-flash-exp")
    
    
    @property
    def products_csv_path(self) -> str:
        """Path to products CSV database."""
        return self.get("database.products_csv", "data/database/inventory.csv")
    
    
    @property
    def shops_csv_path(self) -> str:
        """Path to shops CSV database."""
        return self.get("database.shops_csv", "data/database/shops.csv")
    
    
    @property
    def max_search_results(self) -> int:
        """Maximum number of search results to return."""
        return self.get("search.max_results", 10)
    
    
    def __str__(self) -> str:
        """String representation of configuration."""
        return f"Config(app={self.app_name}, version={self.app_version}, recognizer={self.primary_recognizer})"


# Global configuration instance
config = Config()
