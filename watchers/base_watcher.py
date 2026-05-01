"""
Base Watcher Class
All watchers inherit from this abstract base class.
"""
import time
import logging
from pathlib import Path
from abc import ABC, abstractmethod
from datetime import datetime


class BaseWatcher(ABC):
    """Abstract base class for all watcher implementations."""

    def __init__(self, vault_path: str, check_interval: int = 60):
        """
        Initialize the base watcher.

        Args:
            vault_path: Path to the Obsidian vault
            check_interval: Seconds between checks (default: 60)
        """
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.check_interval = check_interval
        self.logger = logging.getLogger(self.__class__.__name__)

        # Ensure the Needs_Action folder exists
        self.needs_action.mkdir(parents=True, exist_ok=True)

        # Configure logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

    @abstractmethod
    def check_for_updates(self) -> list:
        """
        Check for new items to process.

        Returns:
            List of new items to process
        """
        pass

    @abstractmethod
    def create_action_file(self, item) -> Path:
        """
        Create a .md file in the Needs_Action folder.

        Args:
            item: The item to create an action file for

        Returns:
            Path to the created file
        """
        pass

    def run(self):
        """Main loop that continuously checks for updates."""
        self.logger.info(f'Starting {self.__class__.__name__}')
        self.logger.info(f'Monitoring with {self.check_interval}s interval')
        self.logger.info(f'Writing to: {self.needs_action}')

        while True:
            try:
                items = self.check_for_updates()
                if items:
                    self.logger.info(f'Found {len(items)} new item(s)')
                    for item in items:
                        filepath = self.create_action_file(item)
                        self.logger.info(f'Created action file: {filepath.name}')

            except KeyboardInterrupt:
                self.logger.info('Shutting down gracefully...')
                break
            except Exception as e:
                self.logger.error(f'Error: {e}', exc_info=True)

            time.sleep(self.check_interval)

    def generate_timestamp(self) -> str:
        """Generate ISO 8601 timestamp."""
        return datetime.now().isoformat()

    def sanitize_filename(self, text: str, max_length: int = 50) -> str:
        """
        Sanitize text for use in filename.

        Args:
            text: Text to sanitize
            max_length: Maximum length of sanitized text

        Returns:
            Sanitized filename-safe text
        """
        # Remove or replace invalid filename characters
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            text = text.replace(char, '_')

        # Truncate and strip whitespace
        text = text[:max_length].strip()

        # Replace spaces with underscores
        text = text.replace(' ', '_')

        return text
