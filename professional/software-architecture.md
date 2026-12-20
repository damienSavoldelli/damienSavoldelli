[Profile](../README.md) · [Professional](../professional/README.md) · [Engineering](../engineering/README.md) · [Explorations](../explorations/README.md)

# Software architecture and business integrations

## Building applications around business needs

My professional experience includes websites, landing pages, reporting interfaces, APIs and a custom CRM that we continue to evolve. The CRM is one part of a broader set of applications supporting day-to-day business operations.

I work on application architecture, data models, technology choices and integration design, as well as implementation. In an established system, these decisions have to account for existing workflows and dependencies. A new component needs to fit the application it extends, not just look good in isolation.

## Integrating external services

Much of my work has involved connecting applications to services with their own interfaces and operational constraints.

| Area | Work undertaken |
| --- | --- |
| Payments | Payment service provider integrations, e-commerce and MOTO payments, subscriptions, recurring payments and retry workflows. |
| Telephony | IPBX integration, automated dialing, call management and callback workflows. |
| Communications | Email and SMS integrations and campaign automation. |
| Partner applications | Reporting interfaces for activity and commissions. |
| APIs and automation | REST APIs, webhooks, social media integrations and business workflow automation. |

These integrations are not simply a matter of calling an API. They have to support business processes that continue beyond the initial request, such as a recurring payment or a callback. Understanding those processes is part of designing the application.

## Architectural decisions

I prefer to start with the existing application and the business requirement before selecting a framework or architectural pattern. I consider the data model, integration boundaries, maintenance implications and the feasibility of the proposed change.

My responsibilities include preparing specifications and development plans, evaluating technical options and implementing or reviewing the resulting changes. Where a decision involves a new provider or a budget, I present the options and constraints for approval.

I also apply architectural patterns in personal projects. [PEA Tracker](https://github.com/damienSavoldelli/pea-tracker), for example, combines hexagonal architecture with REST and MCP interfaces. Its architecture supports controlled access to application capabilities through both interfaces.

The next area of work is extending business applications with LLM-enabled workflows and controlled access through MCP. The design work is described in [AI solutions engineering](ai-solutions-engineering.md).
