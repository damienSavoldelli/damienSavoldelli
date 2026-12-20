[Profile](../README.md) · [Professional](../professional/README.md) · [Engineering](../engineering/README.md) · [Explorations](../explorations/README.md)

# Legacy modernization and software delivery

## Evolving software without starting over

Maintaining applications over several years means working with decisions made under different technical and business constraints. My work includes refactoring, removing obsolete code, improving performance and security, and introducing tools that help us maintain the existing codebase.

I choose the scope of modernization according to the technical debt and the needs of the application. The appropriate scope depends on the application, the risks of the change and the business needs it must continue to support.

## Application migration: a practical example

A recent modernization effort involves moving applications from an older Debian environment to Debian 13 alongside PHP modernization. My responsibility is on the application side: qualifying the delivered environments, checking application behavior and coordinating corrections with the hosting provider.

During qualification, we encountered issues involving access, database connectivity and messaging services. I investigated logs and differences between environments, proposed corrections to the administrators and checked the changes from the application perspective.

Business priorities temporarily interrupted the migration work. Changes to code, configuration, schemas and dependencies need to be documented so that the work can resume without losing track of what has changed in the meantime.

The migration continues alongside business development, with application qualification and continuity as priorities.

## Maintaining delivery practices

My day-to-day responsibilities also cover Git workflows, application CI/CD, releases, deployments, production incidents and development environments. I use Docker images and Compose for development. Advanced infrastructure administration remains primarily the hosting provider's responsibility.

PHPStan, PHP CS Fixer and Cypress are among the tools I use to support modernization. AI assistants also help with investigation and implementation, but changes still need review and validation.

Related: [Software quality](../engineering/software-quality.md) and [Security and reliability](../engineering/security-and-reliability.md).
