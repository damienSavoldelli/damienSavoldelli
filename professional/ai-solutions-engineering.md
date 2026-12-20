[Profile](../README.md) · [Professional](../professional/README.md) · [Engineering](../engineering/README.md) · [Explorations](../explorations/README.md)

# AI solutions engineering

AI is already part of my professional work, both in business workflows and in software development. My work covers model evaluation, workflow implementation and application architecture.

## Model selection in an automated response workflow

I worked on automated responses using n8n and LLMs. One part of the work was evaluating whether a smaller model could meet the needs of the workflow instead of relying on a more capable model by default.

I compared Haiku and Sonnet in a proof of concept, refined the system prompts and evaluated the responses on selected cases. The results supported choosing Haiku for the evaluated use case. This was a decision based on the workflow's requirements and the observed responses, not a general conclusion that smaller models are always sufficient.

Workflow optimization, security and logging also informed the design. Model selection was based on the requirements of this particular workflow.

## Designing a landing page generation platform

Another project under design is a platform for generating and publishing landing pages across multiple sites. The proposed approach separates AI-assisted generation from the application services responsible for managing content and publication.

The architecture under consideration connects an AI assistant through MCP to a central application API. Authentication, permissions and logging are part of the design, alongside integration with existing business services.

```mermaid
flowchart LR
    A[AI assistant] --> B[MCP interface]
    B --> C[Central application API]
    C --> D[Content and publication services]
    D --> E[Websites]
    C --> F[Business integrations]
```

This conceptual architecture guides development planning and discussions about hosting and security requirements.

## Extending existing business applications

I am also working on the direction of future CRM evolution: LLM integration, MCP access, intelligent workflows and the permissions needed to expose application capabilities safely. These objectives guide the next stages of CRM development.

My Voice AI Platform study focuses on real-time voice agents and telephony integration, with a proof of concept planned. See [Current explorations](../explorations/README.md).

Personal projects complement this work with implementations of LLM execution and structured workflows. [AI Prompt Runner](https://github.com/damienSavoldelli/ai-prompt-runner) focuses on structured LLM execution, while [AI Workflow Architect](https://github.com/damienSavoldelli/notion-ai-architect) implements structured project planning workflows.
