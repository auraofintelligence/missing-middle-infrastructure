# Cloudflare deployment: GitHub Actions

## Current route, 28 November 2026

The Cloudflare Worker `missing-middle-infrastructure` already exists. On its Settings screen the native Git repository Connect control is disabled. Use the external CI/CD token offered on that same screen instead. The GitHub publication workflow now includes a production-only Wrangler deployment step after the checked publication is generated and committed.

### One-time owner action

1. Open [Workers & Pages](https://dash.cloudflare.com/?to=/:account/workers-and-pages) and select **missing-middle-infrastructure**.
2. Open **Settings**, then scroll to **Builds**.
3. Next to **API token for external CI/CD**, click **Create token**. Complete the creation of the token scoped to this Worker, and copy it when shown. Do not reuse another site's token.
4. Open [Add GitHub repository secret](https://github.com/auraofintelligence/missing-middle-infrastructure/settings/secrets/actions/new).
5. Name: `CLOUDFLARE_API_TOKEN`. Secret: paste the token. Click **Add secret**. Never paste this token into chat, source files, or a public issue.
6. Open [Build public company publication](https://github.com/auraofintelligence/missing-middle-infrastructure/actions/workflows/publication.yml), select **Run workflow**, choose **main**, and confirm. Alternatively, tell the project maintainer that the secret has been added.

The account ID is already supplied by the workflow. No second secret, manual build commands, Cloudflare native Git build trigger, watch path, custom domain, or additional account-wide token is required for this deployment route. Do not enable native Workers Builds as well.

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

The workflow continues to build and archive the checked publication without deployment when the token is absent. After the secret is saved, run the workflow on main. A successful build is not a verified deployment until the deploy step succeeds and the Worker address responds with the correct site.

The registered GitHub repository connection may remain unused. Existing repository permissions and other Workers should not be changed. The command centre is separate and must not be deployed using this public configuration.

### Review the plans

- [Full company plan PDF](https://raw.githubusercontent.com/auraofintelligence/missing-middle-infrastructure/main/downloads/Installing-the-Missing-Middle-Plan.pdf)
- [Full company plan](../content/plan.md)
- [Company and operating model](COMPANY-AND-OPERATING-MODEL.md)
- [Command-centre plan](https://github.com/auraofintelligence/missing-middle-command-centre/blob/main/docs/COMMAND-CENTRE-PLAN.md)

Cloudflare reference: [Worker-scoped roles and tokens](https://developers.cloudflare.com/workers/authorization/). The original native build setup guide is available in Git history but is not required for this external CI/CD deployment.
