"""
Template generator for Supply Chain Optimization project.
This script generates boilerplate code files with proper structure.
"""

import os
import logging
from pathlib import Path
from typing import List


class TemplateGenerator:
    """Generate template files for the project."""
    
    def __init__(self, project_root: str = "."):
        self.project_root = Path(project_root)
        
    def create_python_module(
        self, 
        filepath: str, 
        module_name: str,
        description: str,
        imports: List[str] = None,
        classes: List[str] = None
    ):
        """Create a Python module with standard structure."""
        
        imports_section = "\n".join(imports) if imports else "import logging"
        
        template = f'''"""
{module_name}

{description}
"""

{imports_section}


# Configure logging
logger = logging.getLogger(__name__)


'''
        
        if classes:
            for class_name in classes:
                template += f'''
class {class_name}:
    """
    {class_name} class for handling specific functionality.
    """
    
    def __init__(self):
        """Initialize {class_name}."""
        logger.info(f"Initializing {{{class_name}.__name__}}")
        
    def process(self):
        """Main processing method."""
        raise NotImplementedError("Subclass must implement process()")


'''
        
        # Create directory if it doesn't exist
        file_path = self.project_root / filepath
        file_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Write template to file
        with open(file_path, 'w') as f:
            f.write(template)
            
        logger.info(f"Created template: {filepath}")
        
    def create_config_loader(self):
        """Create configuration loader utility."""
        
        template = '''"""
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
'''
        
        filepath = "src/utils/config_loader.py"
        file_path = self.project_root / filepath
        file_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(file_path, 'w') as f:
            f.write(template)
            
        print(f"✓ Created: {filepath}")
        
    def create_logger_setup(self):
        """Create logging setup utility."""
        
        template = '''"""
Logging Setup

Configures logging for the entire application.
"""

import logging
import logging.config
import sys
from pathlib import Path
from datetime import datetime


def setup_logging(
    log_level: str = "INFO",
    log_file: str = None,
    console_output: bool = True
):
    """
    Setup logging configuration.
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Path to log file (optional)
        console_output: Whether to output to console
    """
    
    # Create logs directory if it doesn't exist
    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Configure root logger
    logger = logging.getLogger()
    logger.setLevel(getattr(logging, log_level.upper()))
    
    # Remove existing handlers
    logger.handlers.clear()
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Console handler
    if console_output:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
    
    # File handler
    if log_file:
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        
    logger.info(f"Logging configured: level={log_level}, file={log_file}")
    
    return logger
'''
        
        filepath = "src/utils/logger_setup.py"
        file_path = self.project_root / filepath
        
        with open(file_path, 'w') as f:
            f.write(template)
            
        print(f"✓ Created: {filepath}")


def main():
    """Generate all template files."""
    
    print("=" * 60)
    print("Supply Chain Optimization - Template Generator")
    print("=" * 60)
    
    generator = TemplateGenerator()
    
    # Create utility modules
    print("\n📁 Creating utility modules...")
    generator.create_config_loader()
    generator.create_logger_setup()
    
    print("\n✅ Template generation complete!")
    print("\nNext steps:")
    print("1. Copy .env.example to .env and update values")
    print("2. Run: ./setup_environment.sh")
    print("3. Run: conda activate supply-chain-env")
    print("4. Start building data generation modules")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
