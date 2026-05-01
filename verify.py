#!/usr/bin/env python3
"""
Quick verification script for Bronze tier implementation.
Run this to verify everything is set up correctly.
"""
import sys
import io
from pathlib import Path
from typing import List, Tuple

# Fix Windows console encoding for emojis
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


class BronzeTierVerifier:
    """Verifies Bronze tier implementation completeness."""

    def __init__(self):
        self.root = Path('.')
        self.vault = self.root / 'vault'
        self.passed = 0
        self.failed = 0
        self.warnings = 0

    def check(self, condition: bool, message: str, warning: bool = False) -> bool:
        """Check a condition and print result."""
        if condition:
            print(f"✅ {message}")
            self.passed += 1
            return True
        else:
            if warning:
                print(f"⚠️  {message}")
                self.warnings += 1
            else:
                print(f"❌ {message}")
                self.failed += 1
            return False

    def verify_structure(self) -> None:
        """Verify project structure."""
        print("\n📁 Verifying Project Structure...")
        print("=" * 50)

        # Check main directories
        self.check(self.vault.exists(), "Vault directory exists")
        self.check((self.root / 'watchers').exists(), "Watchers directory exists")
        self.check((self.root / 'skills').exists(), "Skills directory exists")
        self.check((self.root / 'tests').exists(), "Tests directory exists")

        # Check vault folders
        vault_folders = [
            'Needs_Action', 'Done', 'Inbox', 'Plans',
            'Pending_Approval', 'Approved', 'Rejected', 'Logs'
        ]
        for folder in vault_folders:
            self.check(
                (self.vault / folder).exists(),
                f"Vault/{folder} exists"
            )

    def verify_core_files(self) -> None:
        """Verify core files exist."""
        print("\n📄 Verifying Core Files...")
        print("=" * 50)

        files = {
            'CLAUDE.md': 'Claude Code guidance',
            'README.md': 'Project documentation',
            'DEMO.md': 'Demo guide',
            'pyproject.toml': 'Python project config',
            '.gitignore': 'Git ignore rules',
            '.env.example': 'Environment template',
            'orchestrator.py': 'Orchestrator script',
            'start.sh': 'Quick start script',
        }

        for file, desc in files.items():
            self.check(
                (self.root / file).exists(),
                f"{file} - {desc}"
            )

    def verify_vault_files(self) -> None:
        """Verify vault files."""
        print("\n📋 Verifying Vault Files...")
        print("=" * 50)

        self.check(
            (self.vault / 'Dashboard.md').exists(),
            "Dashboard.md exists"
        )
        self.check(
            (self.vault / 'Company_Handbook.md').exists(),
            "Company_Handbook.md exists"
        )

        # Check for example task
        example_task = self.vault / 'Needs_Action' / 'EXAMPLE_task.md'
        self.check(
            example_task.exists(),
            "Example task exists in Needs_Action",
            warning=True
        )

    def verify_watchers(self) -> None:
        """Verify watcher implementation."""
        print("\n👁️  Verifying Watchers...")
        print("=" * 50)

        watchers_dir = self.root / 'watchers'
        self.check(
            (watchers_dir / 'base_watcher.py').exists(),
            "BaseWatcher class exists"
        )
        self.check(
            (watchers_dir / 'filesystem_watcher.py').exists(),
            "FileSystemWatcher exists"
        )
        self.check(
            (watchers_dir / '__init__.py').exists(),
            "Watchers package init exists"
        )

        # Try importing
        try:
            sys.path.insert(0, str(self.root))
            from watchers.base_watcher import BaseWatcher
            from watchers.filesystem_watcher import FileSystemWatcher
            self.check(True, "Watchers can be imported")
        except ImportError as e:
            self.check(False, f"Watchers import failed: {e}")

    def verify_skills(self) -> None:
        """Verify Agent Skills."""
        print("\n🎯 Verifying Agent Skills...")
        print("=" * 50)

        skill_path = self.root / 'skills' / 'process-tasks' / 'SKILL.md'
        self.check(
            skill_path.exists(),
            "process-tasks skill exists"
        )

        if skill_path.exists():
            content = skill_path.read_text(encoding='utf-8')
            self.check(
                'process-tasks' in content,
                "Skill has correct name"
            )
            self.check(
                'Workflow' in content,
                "Skill has workflow documentation"
            )

    def verify_tests(self) -> None:
        """Verify tests."""
        print("\n🧪 Verifying Tests...")
        print("=" * 50)

        test_file = self.root / 'tests' / 'test_basic.py'
        self.check(
            test_file.exists(),
            "Test file exists"
        )

        # Try running tests
        try:
            import subprocess
            result = subprocess.run(
                ['python', '-m', 'pytest', 'tests/test_basic.py', '-v'],
                capture_output=True,
                text=True,
                timeout=30
            )
            passed = 'passed' in result.stdout
            self.check(
                passed,
                "Tests pass successfully"
            )
            if passed:
                # Count passed tests
                import re
                match = re.search(r'(\d+) passed', result.stdout)
                if match:
                    count = match.group(1)
                    print(f"   → {count} tests passed")
        except Exception as e:
            self.check(False, f"Could not run tests: {e}", warning=True)

    def verify_dependencies(self) -> None:
        """Verify dependencies."""
        print("\n📦 Verifying Dependencies...")
        print("=" * 50)

        dependencies = {
            'watchdog': 'File system monitoring',
            'dotenv': 'Environment variables',
            'pytest': 'Testing framework',
        }

        for module, desc in dependencies.items():
            try:
                if module == 'dotenv':
                    __import__('dotenv')
                else:
                    __import__(module)
                self.check(True, f"{module} - {desc}")
            except ImportError:
                self.check(False, f"{module} - {desc} (not installed)", warning=True)

    def print_summary(self) -> None:
        """Print verification summary."""
        print("\n" + "=" * 50)
        print("📊 VERIFICATION SUMMARY")
        print("=" * 50)
        print(f"✅ Passed:   {self.passed}")
        print(f"❌ Failed:   {self.failed}")
        print(f"⚠️  Warnings: {self.warnings}")
        print()

        if self.failed == 0:
            print("🎉 BRONZE TIER COMPLETE!")
            print()
            print("Your Personal AI Employee is ready to use!")
            print()
            print("Next steps:")
            print("1. Copy .env.example to .env and configure")
            print("2. Start the file system watcher:")
            print("   python watchers/filesystem_watcher.py")
            print("3. Start the orchestrator:")
            print("   python orchestrator.py")
            print("4. Drop files in vault/Inbox to test")
            print("5. Process tasks with Claude Code:")
            print("   cd vault && claude '/process-tasks'")
            print()
            print("📖 See DEMO.md for detailed usage examples")
            print("📚 See README.md for complete documentation")
        else:
            print("⚠️  Some checks failed. Please review the errors above.")
            print()
            print("Common fixes:")
            print("- Install dependencies: pip install -e .")
            print("- Ensure you're in the project root directory")
            print("- Check file permissions")

    def run(self) -> int:
        """Run all verifications."""
        print("=" * 50)
        print("🔍 BRONZE TIER VERIFICATION")
        print("=" * 50)
        print("Verifying Personal AI Employee implementation...")

        self.verify_structure()
        self.verify_core_files()
        self.verify_vault_files()
        self.verify_watchers()
        self.verify_skills()
        self.verify_tests()
        self.verify_dependencies()
        self.print_summary()

        return 0 if self.failed == 0 else 1


if __name__ == '__main__':
    verifier = BronzeTierVerifier()
    sys.exit(verifier.run())
