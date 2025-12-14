"""Configuration management for YC Cofounder Matcher."""
import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
load_dotenv()

class Config:
    """Application configuration with .env and CLI override support."""
    
    def __init__(self, cli_args=None):
        """Initialize config with .env defaults and optional CLI overrides."""
        self.cli_args = cli_args or {}
        
        # API Configuration
        self.gemini_api_key = os.getenv('GEMINI_API_KEY', '')
        
        # Evaluation Configuration
        # Threshold of 5 means "worth a 15-min exploratory chat"
        # With base score of 4 in the prompt, most non-disqualified profiles should hit 5
        # Increase to 6 for stricter filtering, decrease to 4 for more invites
        self.evaluation_threshold = int(self._get_value('evaluation_threshold', 
                                                        os.getenv('EVALUATION_THRESHOLD', '5')))
        
        # Rate Limiting
        self.max_invites_per_run = int(self._get_value('max_invites', 
                                                        os.getenv('MAX_INVITES_PER_RUN', '10')))
        self.min_delay_seconds = int(os.getenv('MIN_DELAY_SECONDS', '3'))
        self.max_delay_seconds = int(os.getenv('MAX_DELAY_SECONDS', '8'))
        
        # Interactive Mode
        self.interactive_timeout = int(os.getenv('INTERACTIVE_TIMEOUT', '60'))
        
        # Browser Configuration (default to visible for better UX)
        self.headless = self._get_value('headless', 'false').lower() == 'true'
        
        # Paths
        self.base_dir = Path(__file__).parent
        self.storage_state_path = self.base_dir / 'storage_state.json'
        self.logs_dir = self.base_dir / 'logs'
        self.prompts_dir = self.base_dir / 'prompts'
        
        # Ensure directories exist
        self.logs_dir.mkdir(exist_ok=True)
        
        # User-Agent Pool
        self.user_agents = [
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        ]
    
    def _get_value(self, key, default):
        """Get value from CLI args if present, otherwise use default."""
        return self.cli_args.get(key, default)
    
    def validate(self):
        """Validate required configuration."""
        errors = []
        
        if not self.gemini_api_key:
            errors.append("GEMINI_API_KEY not set in .env file")
        
        if not (self.prompts_dir / 'evaluation.txt').exists():
            errors.append("prompts/evaluation.txt not found")
        
        if not (self.prompts_dir / 'invitation.txt').exists():
            errors.append("prompts/invitation.txt not found")
        
        return errors
