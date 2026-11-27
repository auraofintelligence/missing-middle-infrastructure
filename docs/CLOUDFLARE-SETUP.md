# Cloudflare setup

Target: the owner's Cloudflare Workers account. This repository does not use ChatGPT Sites or deploy to GitHub Pages.

## Public site, short setup

Connect after the GitHub publication workflow has succeeded and committed `content/publication-manifest.json`.

1. In Cloudflare **Workers & Pages**, create a Worker connected to **auraofintelligence/missing-middle-infrastructure**. Add this repository to the Cloudflare GitHub app's selected repositories if it is not offered.
2. Use the settings below.
3. After creating the Worker, set **Settings > Build > Build watch paths** to include only `content/publication-manifest.json`.
4. Keep the successful deployment URL as the actual site address. Configure `SITE_URL` in the GitHub repository's Actions variables later if canonical links and a populated sitemap are wanted, then rerun the publication workflow.

| Setting | Value |
| --- | --- |
| Worker name | `missing-middle-infrastructure` |
| Production branch | `main` |
| Root directory | Repository root |
| Build command | `python scripts/stage_public.py` |
| Deploy command | `npx wrangler deploy` |
| Build watch include path | `content/publication-manifest.json` |
| Build token | Create a new Workers Builds token for this setup, or select an existing token intentionally authorised for this Worker |
| Static assets | `./dist`, already declared in `wrangler.jsonc` |

No Cloudflare API token needs to be pasted into a GitHub file or chat. The native Git integration holds its own build configuration and token. The repository config does not itself connect a GitHub account or create a Cloudflare project.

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

## Primary references checked 27 November 2026

- [Workers Builds Git integration](https://developers.cloudflare.com/workers/ci-cd/builds/git-integration/)
- [Build configuration and token](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/)
- [Build image and Python selection](https://developers.cloudflare.com/workers/ci-cd/builds/build-image/)
- [Build watch paths](https://developers.cloudflare.com/workers/ci-cd/builds/build-watch-paths/)
- [Static Assets directory and Worker-first routing](https://developers.cloudflare.com/workers/static-assets/binding/)
- [Access with Workers and its Static Assets limitations](https://developers.cloudflare.com/workers/configuration/cloudflare-access/)
- [Validating Access JWTs](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/authorization-cookie/validating-json/)
