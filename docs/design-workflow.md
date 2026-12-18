# Design, implement, and review

Use this workflow when a change affects a public contract, shared data, or more than one component. For a small, well-understood fix, write the acceptance criteria yourself and start at **Implement** with the appropriate specialist.

## Run in one chat

1. Install the [Design Workflow Coordinator](../agents/design-workflow-coordinator.agent.md), [Senior Software Architect](../agents/senior-architect.agent.md), [Review and Verification](../agents/review-verification.agent.md), and the [specialist for your stack](../README.md) in the same Copilot workspace or user scope.
2. Select **Design Workflow Coordinator** in the VS Code **Copilot** harness. Send the goal, constraints, and relevant files. For example: “Use the design workflow to enforce a maximum page size of 100 without changing our validation error format.”
3. Check the proposed design and numbered criteria, then explicitly approve them in the same chat. The coordinator delegates implementation and review only after approval. Check the subagent activity for the expected specialist, the scoped changes, and the independent review.

The approval stop is an agent instruction, not a permission barrier. Keep normal Copilot tool approvals enabled. If delegation is unavailable, run the stages manually below.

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
