[Profile](../README.md) · [Professional](../professional/README.md) · [Engineering](../engineering/README.md) · [Explorations](../explorations/README.md)

# Agentic engineering

## Preparing the work before generating code

I use AI coding agents as part of a development process grounded in an understanding of the application. My approach combines specifications, development plans, context engineering and reusable skills.

The preparation depends on the task. A localized correction does not require the same amount of context as an architectural change. I try to provide the relevant constraints and project information while avoiding unnecessary context.

## Choosing how agents work together

I use parallel development with Git Worktrees where tasks can be isolated. My work on orchestration covers the coordination of specialized agents across the software development life cycle.

Sequential execution makes sense when one task depends on the result of another. Parallel execution can be useful for independent work, provided integration and validation are accounted for. I choose the orchestration pattern according to task dependencies and coordination costs.

My work on Harness Engineering focuses on the relationship between agents, their tools, execution environments and feedback mechanisms.

## Evidence and human validation

I retain responsibility for architectural decisions and code changes. Reviews, static analysis and automated tests help evaluate the result. A successful agent response is not by itself evidence that a change is correct.

## Comparative study in preparation

I am preparing a comparison of two agentic development approaches: AIDD with Claude Code and Git Worktrees, and Claude Projects. The proposed common application is an API monitoring platform.

The study is intended to cover initial development, functional evolution, maintenance, refactoring, security and human takeover. Common acceptance criteria and independent validation are planned to make the comparison meaningful. Test coverage and mutation testing are among the evaluation methods under consideration.

The study will document the results against shared evaluation criteria.

Related: [Agentic development in practice](../professional/agentic-development.md).
