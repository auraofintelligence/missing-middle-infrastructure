# Cloudflare deployment: GitHub Actions

## Current route, 28 November 2026

The Cloudflare Worker `missing-middle-infrastructure` already exists. On its Settings screen the native Git repository Connect control is disabled. Use the external CI/CD token offered on that same screen instead. The GitHub publication workflow now includes a production-only Wrangler deployment step after the checked publication is generated and committed.

### Setup complete

The owner created the Worker-specific external CI/CD token and saved it as the GitHub Actions repository secret `CLOUDFLARE_API_TOKEN`. The workflow deployed successfully on [28 November 2026](https://github.com/auraofintelligence/missing-middle-infrastructure/actions/runs/46121517552). Commits to `main` trigger publication and deployment; pull requests validate without deploying. No manual owner setup is outstanding for this route. Do not disclose or recreate the token.

### Settings and verification

| Item | Setting |
| --- | --- |
| Worker | Existing `missing-middle-infrastructure` |
| Deployment provider | GitHub Actions |
| Production branch | main only |
| Build | Existing publication workflow, including source and output validation |
| Deployment | `npx --yes wrangler deploy --config wrangler.jsonc` |
| workers.dev | Enabled by deployment configuration |
| Version URLs | Disabled by deployment configuration |
| Branch preview deployments | None; pull requests check the publication without deploying |
| Runtime secrets and bindings | None |
| D1/R2/KV/cron | None needed |
| Custom domains | None selected |

The deploy step succeeded and the [live Worker](https://missing-middle-infrastructure.auraofintelligence.workers.dev/) responded with the site. See [verification](VERIFICATION.md). A future build success alone does not prove a future deployment without its deploy step.

The registered GitHub repository connection may remain unused. Existing repository permissions and other Workers should not be changed. The command centre is separate and must not be deployed using this public configuration.

### Review the plans

- [Full company plan PDF](https://raw.githubusercontent.com/auraofintelligence/missing-middle-infrastructure/main/downloads/Installing-the-Missing-Middle-Plan.pdf)
- [Full company plan](../content/plan.md)
- [Company and operating model](COMPANY-AND-OPERATING-MODEL.md)
- [Command-centre plan](https://github.com/auraofintelligence/missing-middle-command-centre/blob/main/docs/COMMAND-CENTRE-PLAN.md)

Cloudflare reference: [Worker-scoped roles and tokens](https://developers.cloudflare.com/workers/authorization/). The original native build setup guide is available in Git history but is not required for this external CI/CD deployment.
