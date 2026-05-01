"""
Basic tests for Bronze tier implementation.
"""
import pytest
from pathlib import Path
import tempfile
import shutil


def test_vault_structure():
    """Test that vault structure exists."""
    vault = Path('./vault')
    assert vault.exists(), "Vault folder should exist"

    required_folders = [
        'Needs_Action',
        'Done',
        'Inbox',
        'Plans',
        'Pending_Approval',
        'Approved',
        'Rejected',
        'Logs'
    ]

    for folder in required_folders:
        folder_path = vault / folder
        assert folder_path.exists(), f"{folder} should exist in vault"


def test_dashboard_exists():
    """Test that Dashboard.md exists."""
    dashboard = Path('./vault/Dashboard.md')
    assert dashboard.exists(), "Dashboard.md should exist"

    content = dashboard.read_text(encoding='utf-8')
    assert 'Dashboard' in content, "Dashboard should contain title"
    assert 'Status Overview' in content, "Dashboard should have status section"


def test_handbook_exists():
    """Test that Company_Handbook.md exists."""
    handbook = Path('./vault/Company_Handbook.md')
    assert handbook.exists(), "Company_Handbook.md should exist"

    content = handbook.read_text(encoding='utf-8')
    assert 'Company Handbook' in content, "Handbook should contain title"
    assert 'Operating Rules' in content, "Handbook should have rules"


def test_skill_exists():
    """Test that process-tasks skill exists."""
    skill = Path('./skills/process-tasks/SKILL.md')
    assert skill.exists(), "process-tasks skill should exist"

    content = skill.read_text(encoding='utf-8')
    assert 'process-tasks' in content, "Skill should be named correctly"
    assert 'Workflow' in content, "Skill should have workflow section"


def test_watcher_imports():
    """Test that watcher modules can be imported."""
    try:
        from watchers.base_watcher import BaseWatcher
        from watchers.filesystem_watcher import FileSystemWatcher
        assert True, "Watchers should be importable"
    except ImportError as e:
        pytest.fail(f"Failed to import watchers: {e}")


def test_orchestrator_exists():
    """Test that orchestrator.py exists."""
    orchestrator = Path('./orchestrator.py')
    assert orchestrator.exists(), "orchestrator.py should exist"


def test_gitignore_exists():
    """Test that .gitignore exists and contains important entries."""
    gitignore = Path('./.gitignore')
    assert gitignore.exists(), ".gitignore should exist"

    content = gitignore.read_text(encoding='utf-8')
    assert '.env' in content, ".gitignore should exclude .env"
    assert 'credentials' in content.lower(), ".gitignore should exclude credentials"


def test_env_example_exists():
    """Test that .env.example exists."""
    env_example = Path('./.env.example')
    assert env_example.exists(), ".env.example should exist"

    content = env_example.read_text(encoding='utf-8')
    assert 'VAULT_PATH' in content, ".env.example should have VAULT_PATH"


def test_pyproject_exists():
    """Test that pyproject.toml exists."""
    pyproject = Path('./pyproject.toml')
    assert pyproject.exists(), "pyproject.toml should exist"

    content = pyproject.read_text(encoding='utf-8')
    assert 'personal-ai-employee' in content, "Project name should be correct"
    assert 'watchdog' in content, "Should include watchdog dependency"


def test_readme_exists():
    """Test that README.md exists."""
    readme = Path('./README.md')
    assert readme.exists(), "README.md should exist"

    content = readme.read_text(encoding='utf-8')
    assert 'Bronze Tier' in content, "README should mention Bronze tier"
    assert 'Quick Start' in content, "README should have quick start"


def test_claude_md_exists():
    """Test that CLAUDE.md exists."""
    claude_md = Path('./CLAUDE.md')
    assert claude_md.exists(), "CLAUDE.md should exist"

    content = claude_md.read_text(encoding='utf-8')
    assert 'Personal AI Employee' in content, "CLAUDE.md should describe project"


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
