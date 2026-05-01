---
name: process-tasks
description: Process pending tasks from Needs_Action folder and move completed tasks to Done
version: 1.0.0
---

# Process Tasks Skill

This skill enables the AI Employee to process tasks from the Needs_Action folder, create plans, and manage task lifecycle.

## Purpose

Automatically process pending tasks by:
1. Reading all files in /Needs_Action
2. Understanding the context and requirements
3. Creating a plan in /Plans
4. Taking appropriate action or requesting approval
5. Moving completed tasks to /Done

## Usage

Invoke this skill when you need to process pending tasks:

```
/process-tasks
```

Or with specific parameters:

```
/process-tasks --priority high
/process-tasks --type email
```

## Workflow

### Step 1: Scan Needs_Action Folder

Read all markdown files in the vault/Needs_Action folder. Each file represents a task that needs attention.

### Step 2: Analyze Each Task

For each task file:
- Read the frontmatter to understand task type, priority, and status
- Read the content to understand what action is needed
- Check Company_Handbook.md for relevant rules

### Step 3: Create a Plan

For non-trivial tasks, create a plan file in /Plans:

```markdown
---
task_id: [original filename]
created: [timestamp]
status: pending
---

## Objective
[What needs to be accomplished]

## Steps
- [ ] Step 1
- [ ] Step 2
- [ ] Step 3

## Approval Required
[List any actions that need human approval]

## Notes
[Any additional context or considerations]
```

### Step 4: Take Action or Request Approval

**If action requires approval:**
- Create an approval request file in /Pending_Approval
- Include all relevant details
- Wait for human to move file to /Approved

**If action can proceed:**
- Execute the action
- Log the result
- Update the task status

### Step 5: Complete the Task

When task is finished:
- Move the original file from /Needs_Action to /Done
- Move the plan file from /Plans to /Done
- Update Dashboard.md with completion
- Log the action in /Logs

## Task Types

### Email Tasks
- Draft responses to emails
- Categorize and prioritize
- Flag spam or urgent items

### File Tasks
- Process dropped files
- Categorize and organize
- Extract relevant information

### General Tasks
- Follow instructions in task description
- Break down complex tasks into steps
- Request clarification if needed

## Rules

1. **Always read Company_Handbook.md first** to understand operating rules
2. **Never skip approval** for sensitive actions
3. **Always log actions** in /Logs/YYYY-MM-DD.json
4. **Keep Dashboard.md updated** with current status
5. **Move completed tasks** to /Done immediately

## Error Handling

If you encounter an error:
1. Log the error in /Logs
2. Create a note in the task file explaining the issue
3. Move the task to /Needs_Action with status: error
4. Do not retry automatically - wait for human review

## Examples

### Example 1: Simple File Processing

Input: FILE_document.pdf.md in /Needs_Action

Action:
1. Read the metadata
2. Determine file type and purpose
3. Move to appropriate folder
4. Update Dashboard
5. Move task to /Done

### Example 2: Email Response (Requires Approval)

Input: EMAIL_client_inquiry.md in /Needs_Action

Action:
1. Read the email content
2. Draft a response
3. Create approval request in /Pending_Approval
4. Wait for approval
5. When approved, send email (via MCP)
6. Move task to /Done

### Example 3: Complex Multi-Step Task

Input: PROJECT_setup.md in /Needs_Action

Action:
1. Read task requirements
2. Create detailed plan in /Plans
3. Break into subtasks
4. Process each subtask
5. Request approvals as needed
6. Complete and move to /Done

## Integration with Other Components

- **Watchers:** Create tasks in /Needs_Action
- **Orchestrator:** Triggers this skill periodically
- **MCP Servers:** Execute external actions
- **Dashboard:** Shows task status and progress

## Success Criteria

A task is successfully processed when:
- [ ] Task has been analyzed and understood
- [ ] Plan created (if needed)
- [ ] Action taken or approval requested
- [ ] Task moved to /Done
- [ ] Dashboard updated
- [ ] Action logged

## Notes

- This is a Bronze tier skill - it handles basic task processing
- Silver tier will add more sophisticated reasoning
- Gold tier will add autonomous multi-step execution
- Always prioritize safety and require approval when uncertain
