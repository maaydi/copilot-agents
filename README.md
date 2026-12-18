# GitHub Copilot agents

Reusable `.agent.md` playbooks for seven engineering roles:

| Agent | Use for |
|---|---|
| [Kubernetes / Minikube](agents/k8s-minikube-expert.agent.md) | Local manifests, workload configuration, and troubleshooting |
| [Angular](agents/senior-angular-dev.agent.md) | Angular and TypeScript features, state, forms, and tests |
| [Software architect](agents/senior-architect.agent.md) | Design decisions, system boundaries, and migration trade-offs |
| [Java / Spring Boot](agents/senior-java-dev.agent.md) | Java services, persistence, concurrency, and tests |
| [Python / FastAPI](agents/senior-python.agent.md) | Typed APIs, SQLAlchemy, Alembic migrations, and tests |
| [React Native](agents/senior-react-native.agent.md) | Mobile features, native integrations, and New Architecture migrations |
| [React](agents/senior-react.agent.md) | Web UI, data fetching, state, and behavior-driven tests |

## Use in VS Code

1. Copy the desired `.agent.md` files from `agents/` into `.github/agents/` in your project, or into `~/.copilot/agents/` (`%USERPROFILE%\.copilot\agents\` on Windows) for personal use across projects.
2. Select the **Copilot** harness, then pick the agent in Chat. Use **Chat: Open Customizations** to check that the agent is listed without file errors.
3. Try a small representative task and review what changed, which tools ran, and which checks passed.

The agents use [documented Copilot tool aliases](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference#_tools) and do not pin a model. They guide the selected model; they do not guarantee correctness or replace verification. Check your project's versions, instructions, dependencies, and test commands before applying examples.
