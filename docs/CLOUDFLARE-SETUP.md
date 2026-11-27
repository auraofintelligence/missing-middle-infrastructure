# Cloudflare setup: exact steps

## Review the plans now

No Cloudflare setup is needed to read these:

- [Full company plan, PDF](https://raw.githubusercontent.com/auraofintelligence/missing-middle-infrastructure/main/downloads/Installing-the-Missing-Middle-Plan.pdf)
- [Short company and operating model](COMPANY-AND-OPERATING-MODEL.md)
- [Command-centre and CMS plan](https://github.com/auraofintelligence/missing-middle-command-centre/blob/main/docs/COMMAND-CENTRE-PLAN.md)
- [Full company plan as a web-readable document](../content/plan.md)

The company website and downloads are built. The command centre is a written application plan; there is no running command-centre interface yet.

## Put the company website online

**Component to create now:** one Cloudflare **Worker**, named `missing-middle-infrastructure`, connected to its GitHub repository. Its static website files are already configured. This public site requires no database, R2 bucket or Access application.

### 1. Add this repository to your existing selected access

1. Open [GitHub: Installed GitHub Apps](https://github.com/settings/installations).
2. Find **Cloudflare Workers and Pages** and select **Configure**.
3. Scroll to **Repository access**.
4. Keep **Only select repositories** selected.
5. In **Select repositories**, add **missing-middle-infrastructure**. Keep your existing selected repositories.
6. Select **Save**.

Only this new repository needs to be added for this deployment. Leave `missing-middle-command-centre` until its application is ready to deploy. Whole-account repository access is not required.

### 2. Create the application in Cloudflare

1. Open [Cloudflare: Workers & Pages](https://dash.cloudflare.com/?to=/:account/workers-and-pages). Choose your Cloudflare account if prompted.
2. Select **Create application**.
3. Select the **GitHub** import option. Complete GitHub authorisation if prompted.
4. Select the account **auraofintelligence** and repository **missing-middle-infrastructure**.
5. On the project configuration screen, enter:

| Field | Exact value |
| --- | --- |
| Project / Worker name | `missing-middle-infrastructure` |
| Production branch | `main` |
| Build command | `python scripts/stage_public.py` |
| Deploy command | `npx wrangler deploy` |
| Root directory, if shown | Leave blank, or keep the default `/`, for the repository root |
| API token, if shown | **Create new token**, allowing Cloudflare to create it |
| Build variables / secrets | Leave empty for this first deployment |

6. Select **Save and Deploy**.
7. When deployment succeeds, open the **workers.dev** link shown for this Worker. That is the website to review.

The assets directory is already `./dist` in `wrangler.jsonc`; there is no separate assets component to create. If you are shown a Pages **Framework preset** or **Build output directory** form, return to **Create application** and choose the Worker GitHub import.

### 3. Set one update rule

1. Open your **missing-middle-infrastructure** Worker.
2. Open **Settings** > **Build** (some dashboard versions label it **Builds**).
3. Find **Build watch paths** and edit it.
4. Replace the default include `*` with `content/publication-manifest.json`.
5. Leave exclude paths empty, then **Save**.

This makes Cloudflare deploy the checked publication after GitHub finishes generating it.

**Finished:** the public website can now be reviewed at the displayed workers.dev address. A custom domain, `SITE_URL` and the private command-centre resources can be handled separately.

<details>
<summary>Technical background and later configuration</summary>

## Automatic update path

A source change on main starts the GitHub publication workflow. That workflow regenerates the website, PDF, Word edition, role briefs and source pack, validates them, then commits the generated output and its hash manifest. Cloudflare's watch path responds to that completed publication.

Cloudflare runs the staging script to verify that source and output still match the manifest, copies only the public inventory into dist, and deploys it. An incomplete or stale publication fails before upload. Source changes made during a cloud build are not silently rebased into older generated output.

The document build runs on GitHub's Ubuntu runner with LibreOffice. Cloudflare's documented build image supports Python; the staging step uses Python's standard library. The Cloudflare deploy step therefore does not need to install or run the document production toolchain.

## Address and preview settings

No prospective workers.dev address is treated as live. Leave `SITE_URL` unset for the first deployment. Relative navigation works; canonicals and sitemap advertisements are omitted until an actual address is configured.

If set, `SITE_URL` belongs in the GitHub repository Actions variable so generated documents and web metadata agree. A differing Cloudflare build variable is rejected. Rerun the publication workflow after changing it.

The Wrangler configuration disables version preview URLs. Treat any branch-preview settings in Cloudflare separately and keep them disabled for this initial publication. The private command centre will require its own access protection on every enabled hostname and preview.

## Public inventory

The staging script publishes known HTML pages, approved assets, current public briefs, the manuscript and public source registers, generated downloads, original source files/readers, and rights/discovery files. It excludes README, AGENTS, planning docs, workflows, scripts and private backend material.

The source archive is a defined bundle of already-public original documents, registers and rights files. It is not a full repository or command-centre export.

## Private command centre

Its repository and deployment are separate. Do not deploy the public asset configuration as the command centre. That application needs a Worker which authenticates before serving assets, server-side permission checks, separate D1 and private R2 resources, independent demo data, and recorded restore checks. A private GitHub repository alone does not secure a deployed URL.

Database migrations and application deployment are separate operations. Verify the actual access policy, issuer/audience, account provisioning, resource bindings and runtime rejection behaviour before storing real project records. The full private plan defines the implementation gates.


</details>

## Official instructions checked 27 November 2026

- [Create application, import GitHub, Save and Deploy](https://developers.cloudflare.com/workers/ci-cd/builds/)
- [GitHub app installation and selected repository access](https://developers.cloudflare.com/workers/ci-cd/builds/git-integration/github-integration/)
- [Project fields and Cloudflare-generated build token](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/)
- [Settings > Build > Build watch paths](https://developers.cloudflare.com/workers/ci-cd/builds/build-watch-paths/)
