# Missing Middle Infrastructure

**Community compute. Useful heat. Local capability.**

A proposed Australian infrastructure delivery company, developed from [Installing the Missing Middle](https://github.com/auraofintelligence/installing-the-missing-middle). The company coordinates sites, funding, procurement, specialist installation, commissioning and an agreed transition into local management. This is a working business and delivery model, not a statement that a company has been registered or contracts awarded.

## Role in Aura of Intelligence

This is the community-compute infrastructure delivery component of **[Aura of Intelligence](https://auraofintelligence.github.io/)**, Luke Nathan Hayes's single master system for Joyful Responsible Abundance. It develops the proposed pathway from postcode and host discovery to site feasibility, finance, procurement, specialist installation, commissioning, heat reuse and local co-operative management. The financing workbench, private delivery workspace and Ready SET Co-op provide connected parts of that pathway, with their actual responsibilities recorded separately.

[Open the website](https://missing-middle-infrastructure.auraofintelligence.workers.dev/) · [Explore the master system's project map](https://auraofintelligence.github.io/project-atlas/)

## The operating model

- Invite participation across all postcodes in parallel. The planning scenario remains 3,000 rack-equivalent nodes for a future population of 30 million, with deployment following suitable hosts, workloads, people, finance and engineering.
- Develop local ready SET Co-op capacity alongside site development. Once the relevant co-op is established and has accepted a defined agreement, it can provide contracted outreach, workforce, training, media and management services.
- Aim for local management at commissioning or soon afterwards. If the receiving operator is not ready, name the interim operator, retained responsibilities, review date and remaining conditions.
- Record management commencement separately from asset ownership, progressive acquisition, data custody and software hosting.
- Engage specialist suppliers through bounded work packages. The identified UPS pathway is UPS installation only, subject to the supplier's own agreement. It does not appoint a wider delivery team or imply broader services.
- Keep installer margin, operating fees, investor returns, acquisition payments and hardware renewal budgets distinct. Keep voluntary contribution and non-monetary C-Hour separate from money.

## Read the foundation

[Company and operating model](docs/COMPANY-AND-OPERATING-MODEL.md)  
[Implementation and acceptance matrix](docs/IMPLEMENTATION-MATRIX.md)  
[Cloudflare setup](docs/CLOUDFLARE-SETUP.md)  
[Source and system audit](docs/SYSTEMS-AUDIT.md)  
[Current direction](briefs/current-direction.md)  
[Full public manuscript](content/plan.md)

The separate [Missing Middle Command Centre](https://github.com/auraofintelligence/missing-middle-command-centre) now has a deployed private workspace, Webmaster account, isolated fictional demonstration, project records and national postcode/catchment planning. Its later delivery, grant administration, private file storage, payment and co-op handover integrations remain under development. This public site contains explanatory material and approved public output only. A repository's visibility does not itself secure a deployed application.

## Connected programmes

- [Missing Middle Financing](https://github.com/auraofintelligence/missing-middle-financing): separate editable financial, staffing, training and agreement-planning workbench, including spreadsheet export and a preserved document archive.

- [ready SET Co-op](https://ready-setco.auraofintelligence.workers.dev/index.html): formation, workforce and local operations pathway.
- [Co-op formation and governance source](https://github.com/auraofintelligence/ready-set-co-op-trust-hub): separately maintained.
- [Cultural Intelligence Node](https://github.com/auraofintelligence/ready-set-co-op-cultural-intelligence-node): local workloads, learning, cultural permissions and node briefs.
- [Joyful Responsible Abundance](https://auraofintelligence.github.io/joyful-responsible-abundance/index.html): wider purpose, shared capacity and practical local control.

The co-op hub is being developed independently. This repository defines its own integration boundary and does not modify that hub.

## Hosting and current status

The public site is live on the owner's **Cloudflare Workers account** at [missing-middle-infrastructure.auraofintelligence.workers.dev](https://missing-middle-infrastructure.auraofintelligence.workers.dev/). Commits to `main` trigger checked publication and production deployment through GitHub Actions using a Worker-scoped external CI/CD token. See the [deployment setup](docs/CLOUDFLARE-SETUP.md) and [publication workflow](.github/workflows/publication.yml). Native Workers Builds is not required. No ChatGPT Sites project is used.

The [28 November deployment run](https://github.com/auraofintelligence/missing-middle-infrastructure/actions/runs/46121517552) completed successfully. Cloudflare reports the new version fully deployed, and the homepage, source register, downloads page and new favicon were checked live. The PDF URL opens, but page rendering in the browser PDF viewer was not confirmed. See [verification](docs/VERIFICATION.md). The public site has no database or login service. The separate command centre has an initial operational implementation; consult its [current build status](https://github.com/auraofintelligence/missing-middle-command-centre/blob/main/docs/BUILD-STATUS.md) for the actual release and outstanding gates. The original company implementation matrix is an earlier plan, not the current command-centre inventory.

## Source, rights and continuity

The original repository remains unchanged. This is an independent derivative, with source provenance recorded in [FORK-PROVENANCE.md](FORK-PROVENANCE.md). Existing source documents and artwork keep their original rights and provenance. The active company material uses role-based responsibilities.

[Strange But True Public Source Licence](LICENCE.md). Original work copyright 2026 Luke Nathan Hayes / Strange But True / Aura of Intelligence. Commercial and corporate rights remain reserved.

Updated 28 November 2026. Australian English, AUD and metric units.
