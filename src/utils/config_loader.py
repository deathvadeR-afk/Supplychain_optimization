"""
Configuration Loader

Handles loading and accessing configuration from YAML and environment variables.
"""

import os
import yaml
from pathlib import Path
from typing import Any, Dict
from dotenv import load_dotenv
import logging


logger = logging.getLogger(__name__)


class ConfigLoader:
    """Load and manage configuration settings."""
    
    def __init__(self, config_path: str = "config/config.yaml"):
        """
        Initialize configuration loader.
        
        Args:
            config_path: Path to YAML configuration file
        """
        self.config_path = Path(config_path)
        self._config = None
        self._load_env()
        self._load_yaml()
        
    def _load_env(self):
        """Load environment variables from .env file."""
        env_path = Path(".env")
        if env_path.exists():
            load_dotenv(env_path)
            logger.info("Loaded environment variables from .env")
        else:
            logger.warning(".env file not found, using system environment variables")
            
    def _load_yaml(self):
        """Load YAML configuration file."""
        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file not found: {self.config_path}")
            
        with open(self.config_path, 'r') as f:
            self._config = yaml.safe_load(f)
            
        logger.info(f"Loaded configuration from {self.config_path}")
        
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value by key.
        
        Args:
            key: Configuration key (supports dot notation, e.g., 'kafka.topics.sales_transactions')
            default: Default value if key not found
            
        Returns:
            Configuration value
        """
        keys = key.split('.')
        value = self._config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
                
        return value
        
    def get_env(self, key: str, default: Any = None) -> Any:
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
    def config(self) -> Dict:
        """Get full configuration dictionary."""
        return self._config


# Global configuration instance
config = ConfigLoader()
