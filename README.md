# GitHub Copilot agents

Reusable `.agent.md` playbooks for development, architecture, and code review:

| Agent | Use for |
|---|---|
| [Kubernetes / Minikube](agents/k8s-minikube-expert.agent.md) | Local manifests, workload configuration, and troubleshooting |
| [Angular](agents/senior-angular-dev.agent.md) | Angular and TypeScript features, state, forms, and tests |
| [Software architect](agents/senior-architect.agent.md) | Design decisions, system boundaries, and migration trade-offs |
| [Java / Spring Boot](agents/senior-java-dev.agent.md) | Java services, persistence, concurrency, and tests |
| [Python / FastAPI](agents/senior-python.agent.md) | Typed APIs, SQLAlchemy, Alembic migrations, and tests |
| [React Native](agents/senior-react-native.agent.md) | Mobile features, native integrations, and New Architecture migrations |
| [React](agents/senior-react.agent.md) | Web UI, data fetching, state, and behavior-driven tests |
| [Review and Verification](agents/review-verification.agent.md) | Read-only review of changes against acceptance criteria and test evidence |
| [Design Workflow Coordinator](agents/design-workflow-coordinator.agent.md) | Save a design, then delegate implementation and review after approval in the same or a new chat |
| [Lead](agents/lead.agent.md) | Delegate questions and small coding tasks to local agents, then review changes before approving them |

## Use in VS Code

1. Copy the desired `.agent.md` files from `agents/` into `.github/agents/` in your project, or into `~/.copilot/agents/` (`%USERPROFILE%\.copilot\agents\` on Windows) for personal use across projects.
2. Select the **Copilot** harness, then pick the agent in Chat. Use **Chat: Open Customizations** to check that the agent is listed without file errors.
3. Try a small representative task and review what changed, which tools ran, and which checks passed.

Agents that declare a tool list use [documented Copilot tool aliases](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference#_tools). Lead omits the list and requires configured `delegate_*` MCP tools for delegation. The agents do not pin a model. They guide the selected model; they do not guarantee correctness or replace verification. Check your project's versions, instructions, dependencies, and test commands before applying examples.

## Workflows

Use [Design → Implement → Review](docs/design-workflow.md) to carry the same acceptance criteria from the architect to a specialist and then to the read-only reviewer. Run the stages yourself or select the **Design Workflow Coordinator** to save the design in the workspace and continue after explicit approval. For small fixes, use the manual workflow and start at implementation.

## Validate changes

The [GitHub Actions workflow](.github/workflows/validate-agents.yml) checks agent frontmatter, unique display names, built-in Copilot aliases in explicitly declared tool lists, and local README links on pushes and pull requests. Run the same checks from the repository root with Python 3.12:

```shell
python -m pip install -r scripts/requirements.txt
python -B -m unittest discover -s scripts
python -B scripts/validate_agents.py
```

Use the [manual smoke tests](tests/smoke-tests.md) in VS Code to verify how each agent behaves on a representative task.
