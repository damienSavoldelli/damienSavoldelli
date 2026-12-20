[Profile](../README.md) · [Professional](../professional/README.md) · [Engineering](../engineering/README.md) · [Explorations](../explorations/README.md)

# Software quality

## Quality in an evolving codebase

A substantial part of my work involves maintaining and improving existing applications. I use code review, refactoring and static analysis to address maintainability issues while continuing to deliver business changes.

In PHP projects, I work with PHPStan and PHP CS Fixer. Cypress is part of my testing toolkit for web applications. These tools serve different purposes: consistent formatting, detection of code issues and validation of application behavior.

## Testing at different levels

My testing approach includes unit, functional, end-to-end and mutation testing. The appropriate combination depends on the project and the change being made. I select testing techniques according to the application, its constraints and the risks introduced by each change.

For AI-assisted changes, the same quality requirements apply. Generated tests need review just as generated implementation code does. A passing test suite is useful evidence, but it does not establish that the specification is complete or that every relevant behavior is covered.

## Quality in personal projects

[AI Prompt Runner](https://github.com/damienSavoldelli/ai-prompt-runner) includes tests and CI around structured prompt execution and output validation. [AI Workflow Architect](https://github.com/damienSavoldelli/notion-ai-architect) includes tests around workflow behavior, including retry and recovery mechanisms.

These projects complement my professional work with quality practices tailored to their own architectures and workflows.

I am also planning to use common testing criteria in my [agentic development comparative study](agentic-engineering.md).
