# Design, implement, and review

Use this workflow when a change affects a public contract, shared data, or more than one component. For a small, well-understood fix, write the acceptance criteria yourself and start at **Implement** with the appropriate specialist.

## Run with the coordinator

1. Install the [Design Workflow Coordinator](../agents/design-workflow-coordinator.agent.md), [Senior Software Architect](../agents/senior-architect.agent.md), [Review and Verification](../agents/review-verification.agent.md), and the [specialist for your stack](../README.md) in the same Copilot workspace or user scope.
2. Select **Design Workflow Coordinator** in the VS Code **Copilot** harness. Send the goal, constraints, and relevant files. For example: “Use the design workflow to enforce a maximum page size of 100 without changing our validation error format.”
3. Open the saved handoff at `.copilot/design-handoffs/<task-slug>.md` in the target workspace. Check the revision, design, numbered criteria, and proposed specialist. Before approval, only the handoff file should change. A revision updates that file and needs separate approval.
4. Approve the current design in the same chat, or open a new chat in the same workspace and select **Design Workflow Coordinator** again. In the new chat, identify the file and revision when approving it. For example:

   > I approve revision 1 of `.copilot/design-handoffs/page-size.md`. Implement it.

   To read the saved design without starting implementation, ask the coordinator to load the file without approving it. The file is a proposal, not a record of approval or implementation progress.
5. After approval, the coordinator invokes the implementation specialist and then the independent reviewer. Check subagent activity for both calls, the scoped changes, and the review evidence.

The approval stop is an agent instruction, not a permission barrier. Keep normal Copilot tool approvals enabled. If delegation is unavailable, run the stages manually below.

The coordinator uses Copilot's native `task` delegation and the installed agents' display names. It does not need the legacy Local harness's `runSubagent` tool or `agents` allowlist. Keep saved handoffs local unless you intend to share them; in other projects, ignore `.copilot/design-handoffs/` if it should stay out of version control.

## 1. Design

Select [Senior Software Architect](../agents/senior-architect.agent.md). Provide the goal, constraints, and relevant code or contracts.

> Design the smallest change that meets the goal. Do not edit files. State the proposed approach, what must stay compatible, numbered acceptance criteria, and how to verify each one. Separate assumptions from decisions and flag any open questions that block implementation.

**Before moving on:** Resolve blocking questions and confirm the acceptance criteria. Keep the approved criteria unchanged across handoffs unless you explicitly revise the scope.

## 2. Implement

Select the specialist from the [agent catalog](../README.md). Pass the approved design, numbered criteria, and affected files.

> Implement the approved design and keep unrelated behavior unchanged. Run the relevant project checks. Report the changed files, the evidence for each acceptance criterion, and any tests or checks you could not run. Flag deviations from the design.

**Hand off:** Provide the actual diff (including tests), the numbered criteria, and the check results. If implementation reveals a contract change the design did not cover, revisit that decision before proceeding.

## 3. Review

Start a fresh chat with [Review and Verification](../agents/review-verification.agent.md). Attach the diff and relevant files, then pass the same criteria and check results. Include the baseline when it is not clear from the diff.

> Review this diff against the supplied acceptance criteria. Cite regressions or missing coverage by file and line. Distinguish what the code and supplied check output establish from what remains unverified. Do not edit files or run commands.

**Finish:** Send actionable findings back to the specialist, then supply the updated diff and new check results for review. Resolve findings or explicitly record accepted risks and any checks still outstanding before merging.

### Example handoff

For an endpoint with a maximum page size of 100, agree on two criteria: **AC1:** `page_size=100` is accepted; **AC2:** `page_size=101` returns the existing validation error format. The backend specialist implements the boundary and shares the two test results. The reviewer checks that the diff preserves the inclusive limit and that both test cases exercise the endpoint.
