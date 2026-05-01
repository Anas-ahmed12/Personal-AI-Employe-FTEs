# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This repository implements a **Personal AI Employee (Digital FTE)** - an autonomous agent system that proactively manages personal and business affairs 24/7. The system uses Claude Code as the reasoning engine, Obsidian as the management dashboard, Python watchers for perception, and MCP servers for external actions.

**Core Architecture Pattern:** Perception → Reasoning → Action

- **Perception Layer:** Python watcher scripts monitor Gmail, WhatsApp, file systems, and banking APIs
- **Memory/GUI:** Obsidian vault (local Markdown) serves as the dashboard and long-term memory
- **Reasoning Layer:** Claude Code reads tasks, creates plans, and writes reports
- **Action Layer:** MCP servers execute external actions (email, browser automation, payments)
- **Safety:** Human-in-the-loop approval workflow for sensitive actions

## Obsidian Vault Structure

The AI Employee operates on a specific folder structure within an Obsidian vault:

```
/Vault/
├── Dashboard.md              # Real-time summary of status
├── Company_Handbook.md       # Rules of engagement for the AI
├── Business_Goals.md         # Objectives, metrics, and targets
├── /Needs_Action/           # Tasks detected by watchers (AI reads from here)
├── /Plans/                  # Plan.md files created by Claude
├── /In_Progress/            # Tasks currently being worked on
├── /Done/                   # Completed tasks (AI moves files here)
├── /Pending_Approval/       # Actions requiring human approval
├── /Approved/               # Human-approved actions (triggers execution)
├── /Rejected/               # Rejected actions
├── /Logs/                   # Audit logs (YYYY-MM-DD.json format)
├── /Accounting/             # Financial transactions
├── /Invoices/               # Generated invoices
├── /Briefings/              # Weekly CEO briefings
└── /Updates/                # Status updates from watchers
```

**Critical Pattern:** Watchers write to `/Needs_Action/`, Claude reads and creates plans, writes approval requests to `/Pending_Approval/`, human moves to `/Approved/`, orchestrator executes, Claude moves completed tasks to `/Done/`.

## Development Commands

### Watcher Scripts

All watcher scripts follow the `BaseWatcher` pattern and run continuously:

```bash
# Start individual watchers (development)
python watchers/gmail_watcher.py
python watchers/whatsapp_watcher.py
python watchers/filesystem_watcher.py
python watchers/finance_watcher.py

# Production: Use PM2 for process management
pm2 start watchers/gmail_watcher.py --interpreter python3 --name gmail-watcher
pm2 start watchers/whatsapp_watcher.py --interpreter python3 --name whatsapp-watcher
pm2 save
pm2 startup
```

### Orchestrator

The master orchestrator coordinates Claude Code execution:

```bash
# Start orchestrator
python orchestrator.py --vault-path /path/to/vault

# With watchdog for auto-restart
python watchdog.py
```

### MCP Servers

MCP servers are configured in `~/.config/claude-code/mcp.json`:

```bash
# Test MCP server connectivity
node mcp-servers/email/index.js --test
node mcp-servers/browser/index.js --test

# Start MCP servers (usually auto-started by Claude Code)
npx @anthropic/email-mcp
npx @anthropic/browser-mcp
```

### Claude Code Invocation

```bash
# Point Claude at the vault and process tasks
claude --cwd /path/to/vault "Check /Needs_Action and process pending tasks"

# Ralph Wiggum loop for autonomous completion
/ralph-loop "Process all files in /Needs_Action, move to /Done when complete" \
  --completion-promise "TASK_COMPLETE" \
  --max-iterations 10
```

## Agent Skills

**All AI functionality must be implemented as Agent Skills** (not inline code). Skills provide reusable, testable, and maintainable automation.

To convert functionality into a skill:
1. Create `/skills/<skill-name>/SKILL.md` with frontmatter and instructions
2. Add any helper scripts to `/skills/<skill-name>/scripts/`
3. Test with `/skill <skill-name>`

Example skill structure:
```
/skills/
├── email-triage/
│   ├── SKILL.md
│   └── scripts/
│       └── priority_classifier.py
└── invoice-generator/
    ├── SKILL.md
    └── scripts/
        └── pdf_generator.py
```

## Security Requirements

### Credential Management
- **Never commit credentials:** All API keys, tokens, and passwords go in `.env` (add to `.gitignore`)
- Use environment variables: `export GMAIL_API_KEY="your-key"`
- Banking credentials must use OS keychain (macOS Keychain, Windows Credential Manager)
- Rotate credentials monthly

### Sandboxing
- Set `DRY_RUN=true` during development to prevent real actions
- All action scripts must support `--dry-run` flag
- Use test/sandbox accounts for Gmail and banking during development
- Implement rate limiting (max 10 emails/hour, max 3 payments/hour)

### Audit Logging
Every action must be logged to `/Vault/Logs/YYYY-MM-DD.json`:
```json
{
  "timestamp": "2026-01-07T10:30:00Z",
  "action_type": "email_send",
  "actor": "claude_code",
  "target": "client@example.com",
  "approval_status": "approved",
  "result": "success"
}
```

### Permission Boundaries
| Action | Auto-Approve | Requires Approval |
|--------|--------------|-------------------|
| Email replies | Known contacts | New contacts, bulk sends |
| Payments | < $50 recurring | All new payees, > $100 |
| Social posts | Scheduled posts | Replies, DMs |
| File operations | Create, read | Delete, move outside vault |

## Ralph Wiggum Loop Pattern

The Ralph Wiggum pattern enables autonomous multi-step task completion. It uses a Stop hook that intercepts Claude's exit and re-injects the prompt until the task is complete.

**How it works:**
1. Orchestrator creates state file with prompt
2. Claude works on task
3. Claude tries to exit
4. Stop hook checks: Is task file in `/Done/`?
5. If NO → Block exit, re-inject prompt (loop continues)
6. If YES → Allow exit (complete)

**Two completion strategies:**
- **Promise-based:** Claude outputs `<promise>TASK_COMPLETE</promise>`
- **File movement (preferred):** Stop hook detects when task file moves to `/Done/`

Reference: https://github.com/anthropics/claude-code/tree/main/.claude/plugins/ralph-wiggum

## Human-in-the-Loop (HITL) Pattern

For sensitive actions, Claude creates an approval request file instead of acting directly:

1. Claude detects sensitive action needed
2. Creates file in `/Pending_Approval/ACTION_description.md` with frontmatter
3. Human reviews and moves to `/Approved/` or `/Rejected/`
4. Orchestrator watches `/Approved/` and triggers MCP action
5. Result logged, file moved to `/Done/`

**Always require approval for:**
- Payments to new recipients or > $100
- Emails to new contacts or bulk sends
- Social media replies/DMs
- File deletions
- Any irreversible action

## Watcher Development

All watchers inherit from `BaseWatcher` class:

```python
class BaseWatcher(ABC):
    def __init__(self, vault_path: str, check_interval: int = 60)
    
    @abstractmethod
    def check_for_updates(self) -> list:
        """Return list of new items to process"""
        pass
    
    @abstractmethod
    def create_action_file(self, item) -> Path:
        """Create .md file in Needs_Action folder"""
        pass
```

**Action file format:**
```markdown
---
type: email|whatsapp|file_drop|transaction
from: sender_identifier
priority: high|medium|low
received: ISO8601_timestamp
status: pending
---

## Content
[Message or transaction details]

## Suggested Actions
- [ ] Action item 1
- [ ] Action item 2
```

## Error Handling

### Retry Logic
Use exponential backoff for transient errors (network timeouts, API rate limits):
- Max 3 attempts
- Base delay: 1s, max delay: 60s
- Only retry transient errors, not authentication or logic errors

### Graceful Degradation
- Gmail API down → Queue emails locally, process when restored
- Banking API timeout → Never retry payments automatically
- Claude Code unavailable → Watchers continue collecting
- Obsidian vault locked → Write to temporary folder

### Watchdog Process
The watchdog monitors critical processes and restarts them if they crash:
```bash
python watchdog.py  # Monitors orchestrator and all watchers
```

## Testing Approach

### Unit Tests
```bash
# Test individual watcher logic
pytest tests/test_watchers.py

# Test MCP servers
pytest tests/test_mcp_servers.py
```

### Integration Tests
```bash
# End-to-end flow test (uses test vault)
pytest tests/test_e2e_invoice_flow.py --vault-path tests/fixtures/test_vault
```

### Manual Testing
1. Set `DRY_RUN=true`
2. Drop test file in monitored folder
3. Verify action file created in `/Needs_Action/`
4. Run Claude Code to process
5. Check plan created in `/Plans/`
6. Verify approval request in `/Pending_Approval/`

## Weekly Business Audit

The autonomous business audit runs on schedule (Sunday nights) and generates a CEO briefing:

**Trigger:** Cron job or Task Scheduler
**Process:** Claude reads `Business_Goals.md`, `/Done/` folder, and `Bank_Transactions.md`
**Output:** `/Briefings/YYYY-MM-DD_Monday_Briefing.md` with:
- Revenue summary
- Completed tasks
- Bottlenecks (tasks that took too long)
- Proactive suggestions (unused subscriptions, upcoming deadlines)

## Tiered Implementation

### Bronze (Foundation)
- Obsidian vault with Dashboard.md and Company_Handbook.md
- One working watcher (Gmail OR file system)
- Claude Code reading/writing to vault
- Basic folder structure
- All functionality as Agent Skills

### Silver (Functional Assistant)
- Two+ watchers (Gmail + WhatsApp + LinkedIn)
- Claude reasoning loop creating Plan.md files
- One working MCP server
- HITL approval workflow
- Basic scheduling

### Gold (Autonomous Employee)
- Full cross-domain integration
- Multiple MCP servers
- Weekly business audit with CEO briefing
- Error recovery and graceful degradation
- Comprehensive audit logging
- Ralph Wiggum loop for autonomous completion

### Platinum (Production)
- Cloud deployment (24/7 always-on)
- Work-zone specialization (Cloud vs Local)
- Vault sync via Git or Syncthing
- Odoo Community integration for accounting
- Social media integration (Facebook, Instagram, Twitter)
- Health monitoring and alerting

## Common Patterns

### Creating a New Watcher
1. Inherit from `BaseWatcher`
2. Implement `check_for_updates()` and `create_action_file()`
3. Set appropriate `check_interval` (30-120 seconds)
4. Add to PM2 process list
5. Test with dry-run mode first

### Creating a New MCP Server
1. Follow MCP protocol specification
2. Add to `~/.config/claude-code/mcp.json`
3. Implement health check endpoint
4. Add error handling and retry logic
5. Log all actions to audit trail

### Adding a New Approval Type
1. Define threshold in `Company_Handbook.md`
2. Update Claude's decision logic
3. Create approval file template
4. Add orchestrator handler for approved actions
5. Test with dry-run mode

## Resources

- Claude Code Documentation: https://agentfactory.panaversity.org/docs/AI-Tool-Landscape/claude-code-features-and-workflows
- Agent Skills: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- MCP Protocol: https://modelcontextprotocol.io/introduction
- Ralph Wiggum Plugin: https://github.com/anthropics/claude-code/tree/main/.claude/plugins/ralph-wiggum
- Hackathon Document: Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md
