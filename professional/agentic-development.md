[Profile](../README.md) · [Professional](../professional/README.md) · [Engineering](../engineering/README.md) · [Explorations](../explorations/README.md)

# Agentic development in practice

## Introducing agents into an existing team

I use Claude Code, Codex and Vibe in my development work. The interesting part is not simply generating code faster, but integrating agents into the way an existing team prepares, implements and validates changes.

I work with specifications, development plans, relevant project context and reusable skills. The aim is to give an agent a sufficiently clear task and the information it needs without making every interaction depend on the entire project history.

## Parallel development with Git Worktrees

Git Worktrees allow development tasks to run in separate working directories. I use this isolation when work can proceed independently, rather than assuming that every task benefits from parallel execution.

In one team situation, I helped a colleague correct a test fixture on the main branch while an agent was working on another branch. The two activities could proceed without interrupting the agent's work. This illustrates the practical value of task isolation in everyday team development.

Dependencies between tasks still matter. Work that relies on an earlier architectural decision or implementation may need to be carried out sequentially. Separate worktrees do not remove the need to review and integrate changes.

## Review and adoption

I retain human review and validation of AI-assisted changes, supported by automated tests and static analysis. Introducing agents does not remove responsibility for the resulting code.

My work on agentic development also covers specialized agents, orchestration across the SDLC and Harness Engineering. Within the team, I focus on making agent-assisted development repeatable and compatible with our review and delivery practices.

See [Agentic engineering](../engineering/agentic-engineering.md) for the broader approach and the comparative study I am preparing.
