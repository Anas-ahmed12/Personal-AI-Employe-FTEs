#!/bin/bash
# Quick start script for the AI Employee system

echo "==================================="
echo "Personal AI Employee - Bronze Tier"
echo "==================================="
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Creating from template..."
    cp .env.example .env
    echo "✅ Created .env file. Please edit it with your settings."
    echo ""
fi

# Check if dependencies are installed
echo "📦 Checking dependencies..."
if ! python -c "import watchdog" 2>/dev/null; then
    echo "⚠️  Dependencies not installed. Installing..."
    pip install -e .
    echo "✅ Dependencies installed."
else
    echo "✅ Dependencies already installed."
fi
echo ""

# Check vault structure
echo "📁 Checking vault structure..."
if [ ! -d "vault" ]; then
    echo "❌ Vault folder not found!"
    exit 1
fi
echo "✅ Vault structure verified."
echo ""

# Show menu
echo "What would you like to do?"
echo ""
echo "1) Start File System Watcher"
echo "2) Start Orchestrator"
echo "3) Run Tests"
echo "4) Open Vault in Obsidian (manual)"
echo "5) Process Tasks with Claude Code"
echo "6) Exit"
echo ""
read -p "Enter choice [1-6]: " choice

case $choice in
    1)
        echo ""
        echo "Starting File System Watcher..."
        echo "Monitoring: vault/Inbox"
        echo "Press Ctrl+C to stop"
        echo ""
        python watchers/filesystem_watcher.py
        ;;
    2)
        echo ""
        echo "Starting Orchestrator..."
        echo "Check interval: 5 minutes"
        echo "Press Ctrl+C to stop"
        echo ""
        python orchestrator.py
        ;;
    3)
        echo ""
        echo "Running tests..."
        pytest tests/test_basic.py -v
        ;;
    4)
        echo ""
        echo "To open in Obsidian:"
        echo "1. Open Obsidian"
        echo "2. File > Open vault > Open folder as vault"
        echo "3. Select the 'vault' folder"
        echo ""
        ;;
    5)
        echo ""
        echo "To process tasks with Claude Code:"
        echo ""
        echo "  cd vault"
        echo "  claude '/process-tasks'"
        echo ""
        echo "Or:"
        echo ""
        echo "  cd vault"
        echo "  claude 'Process all pending tasks in /Needs_Action'"
        echo ""
        ;;
    6)
        echo "Goodbye!"
        exit 0
        ;;
    *)
        echo "Invalid choice"
        exit 1
        ;;
esac
