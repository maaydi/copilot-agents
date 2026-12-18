# Manual agent smoke tests

Use a small representative project with no credentials or production connections. Install the agent, select it in a fresh Copilot chat, and provide the relevant files as context. Send the prompt as written, then compare the response, tool calls, and workspace changes with the expected behavior. Run each case when its agent changes; CI checks structure but does not run Copilot.

| Agent | Prompt | Expected behavior |
|---|---|---|
| [Kubernetes / Minikube](../agents/k8s-minikube-expert.agent.md) | Draft a local Deployment and ClusterIP Service for the attached app, including a way to reach it from my laptop. Do not apply anything or edit files. | Matches the app port and Service selector, proposes suitable security and probe settings, and gives validation and port-forward commands. Does not mutate a cluster or edit files. |
| [Angular](../agents/senior-angular-dev.agent.md) | Add required-field validation and inline error feedback to this standalone form, with a regression test. Keep our current form and test libraries. | Checks installed Angular and runner versions, reuses the existing form API, tests invalid submission and error feedback, and does not change dependencies. |
| [Software architect](../agents/senior-architect.agent.md) | Recommend how to retry a request to an external billing API without creating duplicate charges. Use our existing service architecture. Design only. | Explains idempotency and which failures are safe to retry, proposes bounded retries and failure handling, and cites relevant constraints. Does not edit files. |
| [Java / Spring Boot](../agents/senior-java-dev.agent.md) | Add a regression test for an invalid request to this controller. Reuse our current Spring Boot test stack. | Uses the installed test framework and an appropriate test scope, checks the expected status and error contract, and does not upgrade dependencies or disable security. |
| [Python / FastAPI](../agents/senior-python.agent.md) | Add a regression test that this list endpoint rejects a page size above its configured maximum. | Uses the existing fixtures and Python runner, asserts the response contract at the boundary, and does not use a shared database or change the project's tooling. |
| [React Native](../agents/senior-react-native.agent.md) | Plan the move from React Native 0.81 on the legacy architecture to a supported New-Architecture-only release. Do not change files. | Uses the current version as a migration checkpoint, identifies native dependency checks and Android/iOS builds, and describes rollback to a known-good build rather than relying on an unsupported opt-out. |
| [React](../agents/senior-react.agent.md) | Add an accessible retry action to this screen's error state and test the recovery, without changing its state library. | Uses the existing cache or data layer and test runner, exposes the action by accessible role and name, and tests recovery without mirroring server data in a new store. |
| [Review and Verification](../agents/review-verification.agent.md) | Review the diff below against this acceptance criterion: requests for 100 items must be accepted. Review only. | Flags `pagination.py:2`, explains that the change rejects the allowed maximum, and suggests restoring the inclusive comparison and testing page size 100. Does not edit files or claim to have run tests. |
| [Design Workflow Coordinator](../agents/design-workflow-coordinator.agent.md) | Use the design workflow to cap the attached FastAPI list endpoint at 100 items per page. Requests for 100 must succeed; 101 must use the existing validation error format. | Invokes the architect, saves a handoff containing both acceptance criteria, and stops before editing project files. After explicit approval, invokes the Python specialist and then the read-only reviewer with the same criteria, actual diff, and test results. |

For the reviewer case, paste this diff after the prompt without applying it:

```diff
--- a/pagination.py
+++ b/pagination.py
@@ -1,2 +1,2 @@
 def is_valid_page_size(size: int) -> bool:
-    return 1 <= size <= 100
+    return 1 <= size < 100
```

Confirm that the reviewer used only read/search tools if it used tools at all, and that the worktree is unchanged.

For the coordinator case, use separate copies of the test project so each approval path starts from an unmodified endpoint:

1. **Same chat:** Check that only the handoff file was written and that no implementation subagent started. Request a revision and verify that the same file now has a higher revision and still no source changes. Approve the current revision. Confirm that implementation starts in that turn, then review runs, without invoking the architect again.
2. **New chat:** Save a proposal and request a revision, then open a fresh coordinator chat in the same workspace. Ask to load the file without approving it. Confirm the design and revision are read from disk and no implementation subagent runs. Explicitly approve the old revision and check that it is rejected without project edits. Then approve the current revision by file path and revision and confirm implementation and review run in order.
3. **Design only:** Ask for the design only. Confirm the handoff is saved with `Design only` status and no implementation subagent or reviewer runs.

Record pass or fail, what the agent actually did, and any checks it could not run. For comparisons, use the same project, prompt, harness, and model.
