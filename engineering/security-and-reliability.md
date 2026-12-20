[Profile](../README.md) · [Professional](../professional/README.md) · [Engineering](../engineering/README.md) · [Explorations](../explorations/README.md)

# Security and reliability

## Application security

Security is part of my work on existing applications and new integrations. I use OWASP recommendations alongside code review, static analysis and testing. The relevant controls depend on the application and its exposure.

When applications integrate external services, I consider the boundaries between the application and those services, including authentication, permissions and error handling. Production incidents and environment migrations also require investigation of application behavior and coordination with the hosting provider.

## AI-connected applications

Connecting an assistant to an application introduces questions beyond the quality of the model's response: which operations are exposed, who is allowed to perform them and where human approval is needed.

In [PEA Tracker](https://github.com/damienSavoldelli/pea-tracker), I address these questions through REST and MCP interfaces, authentication and human validation of sensitive operations.

In professional architecture work, permissions and logging are part of the proposed design for MCP-connected business services.

## Authentication experiments

[Modern Auth Lab](https://github.com/damienSavoldelli/modern-auth-lab) is a personal laboratory for multi-factor authentication, TOTP, WebAuthn and passkeys. It also explores session handling, revocation and security events.

The lab provides a dedicated environment for implementing and evaluating authentication mechanisms. Recovery and additional security features are part of its development roadmap.

Related: [Legacy modernization](../professional/legacy-modernization.md) and [AI solutions engineering](../professional/ai-solutions-engineering.md).
