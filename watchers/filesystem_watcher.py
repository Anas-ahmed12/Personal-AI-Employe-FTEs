"""
File System Watcher
Monitors a drop folder for new files and creates action items.
"""
import os
import shutil
from pathlib import Path
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import logging


class DropFolderHandler(FileSystemEventHandler):
    """Handler for file system events in the drop folder."""

    def __init__(self, vault_path: str, drop_folder: str):
        """
        Initialize the drop folder handler.

        Args:
            vault_path: Path to the Obsidian vault
            drop_folder: Path to the folder to monitor
        """
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.drop_folder = Path(drop_folder)
        self.logger = logging.getLogger(self.__class__.__name__)

        # Ensure folders exist
        self.needs_action.mkdir(parents=True, exist_ok=True)
        self.drop_folder.mkdir(parents=True, exist_ok=True)

        # Track processed files to avoid duplicates
        self.processed_files = set()

    def on_created(self, event):
        """Handle file creation events."""
        if event.is_directory:
            return

        source = Path(event.src_path)

        # Avoid processing the same file multiple times
        if source in self.processed_files:
            return

        # Ignore temporary files and hidden files
        if source.name.startswith('.') or source.name.startswith('~'):
            return

        self.logger.info(f'New file detected: {source.name}')

        try:
            # Copy file to vault (optional, for reference)
            dest = self.needs_action / f'FILE_{source.name}'
            shutil.copy2(source, dest)

            # Create metadata file
            self.create_metadata(source, dest)

            self.processed_files.add(source)
            self.logger.info(f'Processed file: {source.name}')

        except Exception as e:
            self.logger.error(f'Error processing {source.name}: {e}')

    def create_metadata(self, source: Path, dest: Path):
        """
        Create a metadata markdown file for the dropped file.

        Args:
            source: Original file path
            dest: Destination file path in vault
        """
        meta_path = dest.with_suffix('.md')

        # Get file stats
        stats = source.stat()
        size_kb = stats.st_size / 1024

        content = f"""---
type: file_drop
original_name: {source.name}
size_kb: {size_kb:.2f}
received: {datetime.now().isoformat()}
priority: medium
status: pending
---

## File Information
- **Original Path:** {source.absolute()}
- **File Size:** {size_kb:.2f} KB
- **File Type:** {source.suffix}
- **Copied To:** {dest.name}

## Suggested Actions
- [ ] Review file contents
- [ ] Process or categorize the file
- [ ] Move to appropriate folder when done
- [ ] Archive or delete original if needed

## Notes
New file dropped for processing. Please review and take appropriate action.
"""

        meta_path.write_text(content, encoding='utf-8')


class FileSystemWatcher:
    """Main file system watcher class."""

    def __init__(self, vault_path: str, drop_folder: str = None):
        """
        Initialize the file system watcher.

        Args:
            vault_path: Path to the Obsidian vault
            drop_folder: Path to monitor (defaults to vault/Inbox)
        """
        self.vault_path = Path(vault_path)
        self.drop_folder = Path(drop_folder) if drop_folder else self.vault_path / 'Inbox'
        self.logger = logging.getLogger(self.__class__.__name__)

        # Configure logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

        # Create observer and handler
        self.event_handler = DropFolderHandler(vault_path, self.drop_folder)
        self.observer = Observer()
        self.observer.schedule(
            self.event_handler,
            str(self.drop_folder),
            recursive=False
        )

    def run(self):
        """Start watching the drop folder."""
        self.logger.info(f'Starting FileSystemWatcher')
        self.logger.info(f'Monitoring folder: {self.drop_folder}')
        self.logger.info(f'Writing to: {self.event_handler.needs_action}')

        self.observer.start()

        try:
            while True:
                import time
                time.sleep(1)
        except KeyboardInterrupt:
            self.logger.info('Shutting down gracefully...')
            self.observer.stop()

        self.observer.join()


if __name__ == '__main__':
    import sys
    from dotenv import load_dotenv

    # Load environment variables
    load_dotenv()

    # Get vault path from environment or command line
    vault_path = os.getenv('VAULT_PATH', './vault')
    if len(sys.argv) > 1:
        vault_path = sys.argv[1]

    # Get drop folder from command line or use default
    drop_folder = sys.argv[2] if len(sys.argv) > 2 else None

    # Start the watcher
    watcher = FileSystemWatcher(vault_path, drop_folder)
    watcher.run()
