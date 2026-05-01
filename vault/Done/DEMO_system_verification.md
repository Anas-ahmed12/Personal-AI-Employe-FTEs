---
type: demo_task
priority: medium
status: pending
created: 2026-05-01T16:30:00Z
---

## Demo Task: System Verification

This task demonstrates the complete Bronze tier workflow.

### Task Description

Verify that the Personal AI Employee system is fully operational by:
1. Confirming all components are in place
2. Testing the file detection system
3. Validating the orchestrator coordination
4. Demonstrating Claude Code integration

### Required Actions

- [x] Vault structure created
- [x] Dashboard and Handbook configured
- [x] File system watcher implemented
- [x] Orchestrator running
- [x] Agent skill documented
- [x] All tests passing (11/11)
- [ ] Process this task with Claude Code
- [ ] Move to /Done when complete

### Success Criteria

When Claude Code processes this task, it should:
1. Read this file from /Needs_Action
2. Check Company_Handbook.md for operating rules
3. Understand the task requirements
4. Create a completion report
5. Move this file to /Done
6. Update Dashboard.md

### Notes

This is a safe, low-priority task that demonstrates the full workflow without requiring any external actions or approvals.

---

**Status:** Ready for processing
**Next Step:** Run `claude "/process-tasks"` from the vault directory
