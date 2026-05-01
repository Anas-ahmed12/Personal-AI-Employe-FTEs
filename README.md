# Personal AI Employee - Bronze Tier

A local-first autonomous AI agent system that manages personal and business affairs using Claude Code and Obsidian.

## 🎯 Project Overview

This is a **Bronze Tier** implementation of the Personal AI Employee (Digital FTE) system. It provides:

- ✅ Obsidian vault with Dashboard and Company Handbook
- ✅ File system watcher for monitoring dropped files
- ✅ Claude Code integration for task processing
- ✅ Basic folder structure for task management
- ✅ Agent Skill for processing tasks
- ✅ Human-in-the-loop approval workflow

## 📋 Prerequisites

Before you begin, ensure you have:

- **Python 3.13+** installed
- **Claude Code** subscription (or use free Gemini API with Claude Code Router)
- **Obsidian** v1.10.6+ (optional but recommended for visualization)
- **Git** for version control
- **UV** for Python package management (recommended)

## 🚀 Quick Start

### 1. Clone and Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd Personal-AI-Employe-FTEs

# Copy environment template
cp .env.example .env

# Edit .env and set your vault path
# VAULT_PATH=./vault
```

### 2. Install Dependencies

**Using UV (recommended):**
```bash
uv pip install -e .
```

**Using pip:**
```bash
pip install -e .
```

### 3. Verify Installation

```bash
# Check Python version
python --version  # Should be 3.13+

# Check Claude Code
claude --version

# Verify vault structure
ls vault/
```

## 📁 Project Structure

```
Personal-AI-Employe-FTEs/
├── vault/                      # Obsidian vault (your AI's workspace)
│   ├── Dashboard.md           # Real-time status overview
│   ├── Company_Handbook.md    # Operating rules for AI
│   ├── Needs_Action/          # Tasks detected by watchers
│   ├── Plans/                 # Plans created by Claude
│   ├── Done/                  # Completed tasks
│   ├── Pending_Approval/      # Actions requiring approval
│   ├── Approved/              # Approved actions
│   ├── Rejected/              # Rejected actions
│   ├── Inbox/                 # Drop folder for files
│   └── Logs/                  # Audit logs
├── watchers/                   # Perception layer
│   ├── base_watcher.py        # Abstract base class
│   └── filesystem_watcher.py  # File monitoring
├── skills/                     # Agent Skills
│   └── process-tasks/         # Task processing skill
├── orchestrator.py            # Master coordinator
├── pyproject.toml             # Python dependencies
├── .env.example               # Environment template
└── README.md                  # This file
```

## 🎮 Usage

### Running the File System Watcher

The watcher monitors the `vault/Inbox` folder for new files:

```bash
# Start the watcher
python watchers/filesystem_watcher.py

# Or specify custom paths
python watchers/filesystem_watcher.py ./vault ./custom/drop/folder
```

**What it does:**
- Monitors `vault/Inbox` for new files
- Creates action items in `vault/Needs_Action`
- Generates metadata for each file

### Running the Orchestrator

The orchestrator coordinates everything:

```bash
# Start the orchestrator (checks every 5 minutes)
python orchestrator.py

# Or specify custom vault path
python orchestrator.py ./vault
```

**What it does:**
- Checks for pending tasks in `/Needs_Action`
- Creates trigger files for Claude Code
- Monitors approved actions
- Updates dashboard status

### Processing Tasks with Claude Code

When the orchestrator detects tasks, process them with Claude:

```bash
# Navigate to vault
cd vault

# Use the process-tasks skill
claude "/process-tasks"

# Or give a direct prompt
claude "Process all pending tasks in /Needs_Action using the process-tasks skill"
```

## 🔄 Typical Workflow

1. **Drop a file** into `vault/Inbox`
2. **Watcher detects** it and creates a task in `vault/Needs_Action`
3. **Orchestrator notices** the new task and creates a trigger file
4. **You run Claude Code** to process the task
5. **Claude reads** the task, Company Handbook, and creates a plan
6. **Claude takes action** or requests approval
7. **You approve** (if needed) by moving file to `/Approved`
8. **Claude completes** the task and moves it to `/Done`

## 📖 Using the Vault with Obsidian

1. Open Obsidian
2. Open vault: `File > Open vault > Open folder as vault`
3. Select the `vault` folder
4. View `Dashboard.md` for status overview
5. Edit `Company_Handbook.md` to customize AI behavior

## 🧪 Testing the System

### Test 1: File Drop

```bash
# Create a test file
echo "This is a test document" > vault/Inbox/test.txt

# Check that action file was created
ls vault/Needs_Action/
# Should see: FILE_test.txt.md
```

### Test 2: Manual Task

```bash
# Create a manual task
cat > vault/Needs_Action/TEST_task.md << 'EOF'
---
type: manual_task
priority: medium
status: pending
---

## Task Description
This is a test task to verify the system is working.

## Suggested Actions
- [ ] Read this task
- [ ] Create a plan
- [ ] Move to Done when complete
EOF

# Run orchestrator to detect it
python orchestrator.py
```

### Test 3: Claude Processing

```bash
cd vault
claude "Read the task in /Needs_Action and process it according to Company_Handbook.md"
```

## 🔒 Security Notes

- **Never commit `.env`** - it contains sensitive configuration
- **Keep credentials local** - use environment variables
- **Review approval requests** before moving to `/Approved`
- **Check logs regularly** in `vault/Logs/`
- **DRY_RUN mode** is enabled by default in `.env.example`

## 🐛 Troubleshooting

### Watcher not detecting files

```bash
# Check if watcher is running
ps aux | grep filesystem_watcher

# Check vault path in .env
cat .env | grep VAULT_PATH

# Verify Inbox folder exists
ls -la vault/Inbox/
```

### Orchestrator not triggering

```bash
# Check orchestrator logs
tail -f vault/Logs/orchestrator.log

# Verify Needs_Action has tasks
ls vault/Needs_Action/

# Check permissions
ls -la vault/
```

### Claude Code not processing

```bash
# Verify Claude Code is installed
claude --version

# Check you're in the vault directory
pwd  # Should end with /vault

# Try a simple test
claude "Read Dashboard.md and summarize it"
```

## 📈 Next Steps (Silver Tier)

To upgrade to Silver tier, add:

- [ ] Gmail watcher for email monitoring
- [ ] WhatsApp watcher for message monitoring
- [ ] MCP server for sending emails
- [ ] Automated scheduling (cron/Task Scheduler)
- [ ] LinkedIn integration for posting

## 🤝 Contributing

This is a hackathon project. Feel free to:

- Add new watchers
- Create new Agent Skills
- Improve the orchestrator
- Add tests
- Enhance documentation

## 📚 Resources

- [Claude Code Documentation](https://agentfactory.panaversity.org/docs/AI-Tool-Landscape/claude-code-features-and-workflows)
- [Agent Skills Guide](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Hackathon Document](./Personal%20AI%20Employee%20Hackathon%200_%20Building%20Autonomous%20FTEs%20in%202026.md)
- [CLAUDE.md](./CLAUDE.md) - Detailed technical guidance

## 📝 License

This project is part of the Panaversity AI Employee Hackathon.

## 🎓 Hackathon Info

- **Tier:** Bronze (Foundation)
- **Estimated Time:** 8-12 hours
- **Status:** ✅ Complete
- **Next Tier:** Silver (Functional Assistant)

---

**Built with ❤️ using Claude Code and Obsidian**

*Last Updated: 2026-05-01*
