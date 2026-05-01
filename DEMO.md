# Bronze Tier Demo Guide

This guide walks you through testing the complete Bronze tier implementation.

## ✅ What's Been Built

The Bronze tier includes:

1. **Obsidian Vault Structure**
   - Dashboard.md - Real-time status overview
   - Company_Handbook.md - AI operating rules
   - Folder structure for task management

2. **File System Watcher**
   - Monitors vault/Inbox for new files
   - Creates action items automatically
   - Generates metadata for each file

3. **Orchestrator**
   - Coordinates watchers and Claude Code
   - Checks for pending tasks every 5 minutes
   - Creates trigger files for processing

4. **Agent Skill**
   - process-tasks skill for Claude Code
   - Handles task lifecycle management
   - Implements HITL approval workflow

5. **Complete Documentation**
   - README.md with setup instructions
   - CLAUDE.md with technical guidance
   - Comprehensive test suite

## 🎯 Demo Scenarios

### Scenario 1: File Drop Detection

**Test the file system watcher:**

```bash
# Terminal 1: Start the watcher
python watchers/filesystem_watcher.py

# Terminal 2: Drop a test file
echo "Important client document" > vault/Inbox/client_proposal.txt

# Check the result
ls vault/Needs_Action/
# Should see: FILE_client_proposal.txt and FILE_client_proposal.txt.md
```

**Expected behavior:**
- Watcher detects the new file
- Copies file to Needs_Action
- Creates metadata markdown file
- Logs the action

### Scenario 2: Orchestrator Detection

**Test the orchestrator:**

```bash
# Start the orchestrator
python orchestrator.py

# In another terminal, create a task
cat > vault/Needs_Action/URGENT_client_request.md << 'EOF'
---
type: client_request
priority: high
status: pending
---

## Client Request

Client ABC needs invoice for January services.

## Actions Needed
- [ ] Generate invoice
- [ ] Send to client
- [ ] Log in accounting
EOF

# Watch orchestrator logs
# It will detect the task and create a trigger file
```

**Expected behavior:**
- Orchestrator detects pending task
- Creates TRIGGER_PROCESSING.md
- Logs the detection
- Updates dashboard status

### Scenario 3: Claude Code Processing

**Process tasks with Claude:**

```bash
# Navigate to vault
cd vault

# Run Claude Code with the process-tasks skill
claude "/process-tasks"

# Or use a direct prompt
claude "Read all tasks in /Needs_Action, check Company_Handbook.md for rules, and process each task. Create plans in /Plans for complex tasks, approval requests in /Pending_Approval for sensitive actions, and move completed tasks to /Done."
```

**Expected behavior:**
- Claude reads all pending tasks
- Checks Company_Handbook.md for rules
- Creates plans for complex tasks
- Requests approval for sensitive actions
- Moves completed tasks to /Done
- Updates Dashboard.md

### Scenario 4: Human-in-the-Loop Approval

**Test the approval workflow:**

```bash
# Create a sensitive task that requires approval
cat > vault/Needs_Action/PAYMENT_vendor.md << 'EOF'
---
type: payment
priority: high
status: pending
---

## Payment Request

Pay vendor XYZ $500 for services rendered.

## Details
- Amount: $500
- Vendor: XYZ Corp
- Invoice: #12345
EOF

# Process with Claude
cd vault
claude "Process the payment task in /Needs_Action. According to Company_Handbook.md, payments require approval."

# Claude should create an approval request in /Pending_Approval
ls ../vault/Pending_Approval/

# Review and approve
cat vault/Pending_Approval/PAYMENT_vendor.md
# If approved, move to /Approved
mv vault/Pending_Approval/PAYMENT_vendor.md vault/Approved/

# Orchestrator will detect and log the approval
```

**Expected behavior:**
- Claude recognizes payment requires approval
- Creates approval request file
- Waits for human decision
- Logs the approval when moved
- (In Silver/Gold tier, would execute via MCP)

## 🧪 Running Tests

```bash
# Run all tests
pytest tests/test_basic.py -v

# Expected: 11 tests passed
```

## 📊 Verification Checklist

Use this checklist to verify Bronze tier completion:

- [ ] All required folders exist in vault/
- [ ] Dashboard.md displays correctly
- [ ] Company_Handbook.md has operating rules
- [ ] File system watcher detects dropped files
- [ ] Watcher creates action items in /Needs_Action
- [ ] Orchestrator detects pending tasks
- [ ] Orchestrator creates trigger files
- [ ] process-tasks skill exists and is documented
- [ ] Claude Code can read and process tasks
- [ ] Approval workflow works (manual file moving)
- [ ] All 11 tests pass
- [ ] .gitignore excludes sensitive files
- [ ] README.md has setup instructions

## 🎓 Bronze Tier Requirements Met

According to the hackathon document, Bronze tier requires:

✅ **Obsidian vault with Dashboard.md and Company_Handbook.md**
   - Created with comprehensive templates

✅ **One working Watcher script (Gmail OR file system monitoring)**
   - FileSystemWatcher implemented with full functionality

✅ **Claude Code successfully reading from and writing to the vault**
   - process-tasks skill enables full integration

✅ **Basic folder structure: /Inbox, /Needs_Action, /Done**
   - Complete structure with additional folders for workflow

✅ **All AI functionality implemented as Agent Skills**
   - process-tasks skill follows Agent Skills specification

## 🚀 Next Steps

### Immediate Actions

1. **Test the system:**
   ```bash
   # Run the demo scenarios above
   ```

2. **Customize for your needs:**
   - Edit Company_Handbook.md with your rules
   - Adjust Dashboard.md layout
   - Modify check intervals in orchestrator

3. **Start using it:**
   - Drop files in vault/Inbox
   - Run orchestrator in background
   - Process tasks with Claude Code

### Upgrade to Silver Tier

To move to Silver tier, add:

- [ ] Gmail watcher for email monitoring
- [ ] WhatsApp watcher (Playwright-based)
- [ ] LinkedIn integration for posting
- [ ] MCP server for sending emails
- [ ] Automated scheduling (cron/Task Scheduler)
- [ ] More sophisticated reasoning loops

## 📝 Tips for Success

1. **Keep orchestrator running:**
   ```bash
   # Use PM2 for production
   pm2 start orchestrator.py --interpreter python3 --name ai-employee
   ```

2. **Monitor logs:**
   ```bash
   tail -f vault/Logs/orchestrator.log
   ```

3. **Regular Claude Code sessions:**
   - Process tasks at least daily
   - Review approval requests promptly
   - Keep Dashboard updated

4. **Iterate and improve:**
   - Add custom rules to Company_Handbook.md
   - Create new Agent Skills for specific tasks
   - Enhance the orchestrator logic

## 🎉 Congratulations!

You've successfully built a Bronze tier Personal AI Employee! This foundation provides:

- Automated file monitoring
- Task detection and organization
- Claude Code integration
- Human-in-the-loop safety
- Complete audit trail

**Estimated completion time:** 8-12 hours ✅
**Status:** Bronze Tier Complete 🏆

---

*Ready to submit? Use the form: https://forms.gle/JR9T1SJq5rmQyGkGA*
