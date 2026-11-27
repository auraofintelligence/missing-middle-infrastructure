# Cloudflare: complete setup for the public website

Checked against the repository and current Cloudflare documentation on 27 November 2026.

**Create one Worker:** `missing-middle-infrastructure`. Its website and downloads are already built. The separate command-centre repository currently contains the application plan.

Complete sections 1-3 on the creation screen, then section 4 in one visit to the new Worker's settings. Cloudflare exposes some controls only after the Worker exists; that final settings pass is part of this initial setup.

## Review the plans without deploying

- [Full company plan, PDF](https://raw.githubusercontent.com/auraofintelligence/missing-middle-infrastructure/main/downloads/Installing-the-Missing-Middle-Plan.pdf)
- [Short company and operating model](COMPANY-AND-OPERATING-MODEL.md)
- [Command-centre and CMS plan](https://github.com/auraofintelligence/missing-middle-command-centre/blob/main/docs/COMMAND-CENTRE-PLAN.md)
- [Full company plan in GitHub](../content/plan.md)

## 1. GitHub: keep access limited to selected repositories

1. Open [GitHub > Installed GitHub Apps](https://github.com/settings/installations).
2. Find **Cloudflare Workers and Pages** and select **Configure**.
3. Under **Repository access**, keep **Only select repositories**.
4. Add **missing-middle-infrastructure** to the selected list, retaining your existing selections.
5. Select **Save**.

The command-centre repository does not need to be added for this public-site deployment. This GitHub setting controls repository access. It does not set the permissions of a Cloudflare deployment token.

Source: [GitHub integration and repository access](https://developers.cloudflare.com/workers/ci-cd/builds/git-integration/github-integration/).

## 2. Cloudflare: create application and expand Advanced settings

Open [Cloudflare > Workers & Pages](https://dash.cloudflare.com/?to=/:account/workers-and-pages). Select your account if prompted.

Select **Create application** > **GitHub** / **Continue with GitHub** > **auraofintelligence** > **missing-middle-infrastructure**. Complete GitHub authorisation if requested.

On the configuration screen, **expand Advanced settings before deploying**. Set every applicable field below. Some layouts place the branch or preview control in the main form; others expose it after creation under section 4.

### Project and deployment

| Field | Set it to |
| --- | --- |
| Project / Worker name | `missing-middle-infrastructure`, exactly |
| Git account | `auraofintelligence` |
| Git repository | `missing-middle-infrastructure` |
| Production branch | `main` |
| Build command | `python scripts/stage_public.py` |
| Deploy command | `npx wrangler deploy` |
| Enable Preview Builds / Builds for Preview branches | **Off / unticked** |
| Preview command, if visible | Keep its existing default. With preview builds off, it is unused. New Workers currently default to `npx wrangler preview`. |

Keep `npx wrangler deploy` as the production command. A command that only uploads a version does not make it the active website.

### Advanced settings

| Field | Set it to |
| --- | --- |
| Path / Root directory | Leave blank or retain the default `/`, meaning the repository root |
| API token | **Create new token** in this build form; see section 3 |
| Build variables and secrets | Add one **plain text build variable**: name `SKIP_DEPENDENCY_INSTALL`, value `1` |
| Other build variables | Leave empty |
| Build secrets | Leave empty |

The staging step uses Python's standard library. The build variable skips unnecessary automatic dependency installation; the deploy command still obtains Wrangler through `npx`. The repository's `.python-version` already selects Python `3.12`, so a duplicate `PYTHON_VERSION` is unnecessary. Leave Node/npm at Cloudflare's supported defaults.

Do not add `SITE_URL`, `CLOUDFLARE_API_TOKEN`, or an API key to these variable fields for this native Git integration.

The assets path `./dist` is already in [wrangler.jsonc](../wrangler.jsonc). It is not the project root. If the screen asks for a Pages framework preset and build output directory, return to the Worker GitHub import.

Sources: [Create a Worker](https://developers.cloudflare.com/workers/ci-cd/builds/), [build configuration](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/), [build image and dependency-install setting](https://developers.cloudflare.com/workers/ci-cd/builds/build-image/), [branch controls](https://developers.cloudflare.com/workers/ci-cd/builds/build-branches/).

## 3. API tokens: which section this means

**Use the API token selector inside this Worker's build setup. Choose Create new token there.** Cloudflare creates the token automatically. There is no need to copy another site's token, open a separate token-creation page, or paste a token into the repository.

| Place you might see | Purpose for this setup |
| --- | --- |
| Worker creation / **Settings > Build(s) > API token** | Choose the credential Workers Builds will use to deploy this website |
| **My Profile > API Tokens** | Manually create or edit a user token, only if deliberately using a custom token |
| **Manage Account > API Tokens** | Account-owned tokens; current native Workers Builds documentation supports user tokens only |
| **Settings > Variables & Secrets** | Runtime configuration for application code; no deployment token belongs here for this site |
| GitHub **Only select repositories** | Repository access, separate from Cloudflare API permissions |

**Scope of the automatic token:** Cloudflare's generated permissions include Workers, KV, R2 and zone-routing access plus account/user reads. It is broader than this static site requires. Creating or naming a new token does not restrict it to one Worker. The selected GitHub repository list remains limited as configured in section 1.

This guide uses the documented automatic-token route. A narrower custom user token is a separate deliberate configuration, not an additional required setup step.

Source: [Workers Builds API token permissions and supported token type](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/#api-token).

## 4. Deploy, then complete the settings in one pass

Select **Save and Deploy**, or **Deploy** if that is the displayed label. Once the Worker exists, open **Workers & Pages > missing-middle-infrastructure > Settings**.

Cloudflare's current documentation uses both **Build** and **Builds**. Use the section present in your dashboard.

### A. Build / Builds

| Section | Complete setting |
| --- | --- |
| Git repository / Build configuration | Correct repository; build `python scripts/stage_public.py`; deploy `npx wrangler deploy`; root is the repository root |
| Branch control | Production branch `main`; **Enable Preview Builds off** |
| Alternative preview layout, if present | **Builds > Previews Base > Builds for Preview branches: off**. This is the alternative location, not a second setting to find. |
| Build watch paths: Include | Remove the default `*`. Enter only `content/publication-manifest.json` |
| Build watch paths: Exclude | Empty |
| Build variables and secrets | Confirm plain text `SKIP_DEPENDENCY_INSTALL=1`; no other entries |
| API token | Keep the new token selected for this Worker |
| Build cache | Keep the existing/default state. No change is needed for this staging script. |
| Deploy Hooks | None required; GitHub already triggers publication |

Save each changed section before moving on.

The source publication runs in GitHub Actions. Cloudflare should react to its completed manifest, rather than attempting to stage source changes before the matching downloads exist. The staging script validates file hashes and recreates `dist`; it does not rely on a framework build cache.

If an existing Worker displays a **Set up Worker Previews** migration banner, leave it alone for this configuration.

Sources: [branch controls](https://developers.cloudflare.com/workers/ci-cd/builds/build-branches/), [alternative Previews Base layout](https://developers.cloudflare.com/workers/ci-cd/builds/git-integration/artifacts-integration/#build-production-and-preview-branches), [watch paths](https://developers.cloudflare.com/workers/ci-cd/builds/build-watch-paths/), [cache](https://developers.cloudflare.com/workers/ci-cd/builds/build-caching/), [deploy hooks](https://developers.cloudflare.com/workers/ci-cd/builds/deploy-hooks/).

### B. Domains & Routes

| Entry | Complete setting |
| --- | --- |
| `workers.dev` | **Enabled**. Use the address actually displayed for this Worker. |
| Version URLs, formerly called preview URLs | **Disabled**. The repository already declares `preview_urls: false`. |
| Custom domains / additional routes | No additions for the chosen workers.dev publication. |
| Account-wide workers.dev subdomain | Keep your current subdomain; no rename is needed. |

**Preview Builds and Version URLs are separate controls.** Turning off Version URLs in the repository does not turn off builds on other Git branches. For this repository, both are off while the normal website address stays on.

This matches the existing publication workflow: it commits completed editions on `main`. Branch previews would need a publication workflow designed for those branches before enabling them.

Sources: [Version URLs](https://developers.cloudflare.com/workers/versions-and-deployments/version-urls/), [workers.dev](https://developers.cloudflare.com/workers/configuration/routing/workers-dev/).

### C. Remaining application sections

| Section or component | What to do for this public website |
| --- | --- |
| Runtime **Variables & Secrets** | Add nothing. These are separate from build variables. |
| **Bindings** | No D1, R2, KV, queues or service bindings to add |
| **Triggers / Cron** | No scheduled triggers |
| **Runtime / Compatibility** | Keep the repository configuration: compatibility date `2026-11-27`; no extra flags |
| **Placement / Limits** | No custom placement or CPU settings needed for this assets-only publication |
| **Observability / Logs** | Keep defaults. Use deployment build logs to diagnose a failed build. |
| Access / sign-in | No sign-in required for this public company website |
| Static assets | Already configured as `./dist`, automatic HTML URL handling and the supplied 404 page |

These are explicit no-change decisions for this application. The private CMS requires separate resources and authentication when implemented; its [plan](https://github.com/auraofintelligence/missing-middle-command-centre/blob/main/docs/COMMAND-CENTRE-PLAN.md) remains separate.

## 5. Review the result

1. Open the Worker's **Deployments** tab and confirm the deployment succeeded. Build logs are under **View build history**.
2. Open its displayed **workers.dev** URL.
3. Check the homepage, one chapter, the connections page and the PDF download.

No deployment URL has been recorded as live by this guide. The actual dashboard result determines the address and deployment status.

## What is already supplied by the repository

[wrangler.jsonc](../wrangler.jsonc) provides the Worker name, compatibility date, public workers.dev route, disabled Version URLs, `./dist` assets and 404 handling. [The staging script](../scripts/stage_public.py) publishes an explicit inventory and excludes planning documents, scripts and private backend material.

The [publication workflow](../.github/workflows/publication.yml) creates and checks the website, PDF, Word edition and source pack on GitHub's cloud runner. Cloudflare only checks and stages those completed files. No local build or ChatGPT Sites project is involved.

## Optional address metadata, clearly separate from deployment

The current manifest has an empty `site_url`. Leave `SITE_URL` unset in Cloudflare. Relative navigation works without it.

A future canonical address belongs in **GitHub repository > Settings > Secrets and variables > Actions > Variables > New repository variable**, named `SITE_URL`, followed by rerunning the publication workflow. Generated canonical/sitemap URLs should also be aligned with Cloudflare's HTML URL handling when that address is introduced. This metadata work is not required to view the current website.

A custom domain is a separate naming choice. None has been selected for this project.

## Verification boundary

These instructions were checked against current official documentation and this repository's actual configuration. The owner's authenticated Cloudflare form and saved settings have not been inspected. Field order and labels may differ; this guide includes the documented alternatives rather than claiming that every layout displays every control on the creation screen.
