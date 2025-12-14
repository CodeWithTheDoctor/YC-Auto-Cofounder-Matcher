"""Logging utilities for YC Cofounder Matcher."""
import csv
import logging
from datetime import datetime
from pathlib import Path
from logging.handlers import RotatingFileHandler

class InvitationLogger:
    """CSV logger for invitation tracking."""
    
    def __init__(self, logs_dir: Path):
        """Initialize CSV logger."""
        self.csv_path = logs_dir / 'invitations.csv'
        self._ensure_csv_exists()
    
    def _ensure_csv_exists(self):
        """Create CSV with headers if it doesn't exist."""
        if not self.csv_path.exists():
            with open(self.csv_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([
                    'timestamp', 'candidate_id', 'name', 'score', 
                    'reasoning', 'action', 'message_preview', 'mode'
                ])
    
    def log_action(self, candidate_id: str, name: str, score: int, 
                   reasoning: str, action: str, message: str = '', mode: str = 'auto'):
        """Log a candidate action to CSV."""
        with open(self.csv_path, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            message_preview = message[:50] + '...' if len(message) > 50 else message
            writer.writerow([
                datetime.now().isoformat(),
                candidate_id,
                name,
                score,
                reasoning,
                action,
                message_preview,
                mode
            ])

def setup_error_logger(logs_dir: Path) -> logging.Logger:
    """Set up rotating error logger."""
    logger = logging.getLogger('yc_matcher')
    logger.setLevel(logging.INFO)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_formatter = logging.Formatter('[%(asctime)s] %(message)s', datefmt='%H:%M:%S')
    console_handler.setFormatter(console_formatter)
    
    # File handler with rotation
    file_handler = RotatingFileHandler(
        logs_dir / 'errors.log',
        maxBytes=10 * 1024 * 1024,  # 10MB
        backupCount=3
    )
    file_handler.setLevel(logging.WARNING)
    file_formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(file_formatter)
    
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    return logger
