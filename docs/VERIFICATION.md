# Foundation verification

Verified 27 November 2026 through the repository's cloud publication workflow.

## Evidence

- [Foundation source commit](https://github.com/auraofintelligence/missing-middle-infrastructure/commit/b1cdba2cbc3f1b9e3470065c124e9dd49549a1b3)
- [Successful publication workflow](https://github.com/auraofintelligence/missing-middle-infrastructure/actions/runs/45945894508)
- [Generated publication commit](https://github.com/auraofintelligence/missing-middle-infrastructure/commit/0c53bd4c671de5489fcdb4fafacfc550d0989fc9)
- [Build report](../content/build-report.json)
- [Publication status](../content/publication-status.json)
- [Checked publication inventory and hashes](../content/publication-manifest.json)
- [Separate command-centre plan](https://github.com/auraofintelligence/missing-middle-command-centre/blob/main/docs/COMMAND-CENTRE-PLAN.md)

## What passed

The workflow installed its publication dependencies, compiled the Python scripts, generated current website and Word/PDF editions, produced the source pack, checked the manuscript/output relationship, checked current labels and personal participation references, verified unchanged originals, resolved staged public links and copied the approved public inventory into dist. It then preserved the reviewed artifact and committed generated output.

The report records **12 chapters, 32 HTML pages including source readers, 17 hero images, 19 connected project links and zero build errors**. The manuscript SHA-256 is `d24ca6654b76c66d22ab3a6ca4ad52a4e7d05fe266b7cf2682cbb3c5c62737d5`.

Thirteen of fourteen registered original documents are present. The exact Local Government Funding Inquiry Submission edition identified as D11 was already missing from the source; it remains explicitly recorded as missing. No substitute edition was invented.

## Production deployment, 28 November 2026

- [Successful favicon publication and deployment run](https://github.com/auraofintelligence/missing-middle-infrastructure/actions/runs/46121517552) on source commit `c11f2c5286468e6b38c28a3a2535d0a8873f1b5d`.
- Cloudflare reports deployment `244be680-0743-4d93-82c6-dcabccfef3d6` with version `d58339a8-8316-4c34-9611-5b4618f87bc4` at 100% from 28 November 2026 07:32 UTC.
- [Live homepage](https://missing-middle-infrastructure.auraofintelligence.workers.dev/) displayed the plan and navigation. The [source register](https://missing-middle-infrastructure.auraofintelligence.workers.dev/sources.html) displayed 33 entries and original/reader links; the [downloads page](https://missing-middle-infrastructure.auraofintelligence.workers.dev/downloads.html) displayed PDF, Word and source-pack links.
- The HTML head linked ICO, PNG, SVG and Apple touch icon variants. The [live SVG](https://missing-middle-infrastructure.auraofintelligence.workers.dev/assets/favicon-v2.svg) visibly displayed the mint pillars and gold rack mark.
- The PDF URL opened in the browser, but its viewer did not render a page during this check. The build verified the generated file; visual PDF inspection remains unconfirmed.

## Verification limits

The public Worker is a static-assets publication. It has no Access policy, backend account, D1 database or R2 bucket. No live private application security or full visual acceptance run is claimed.

The command centre contains architecture and build documents only. Its source repository was public during preparation; those documents contain no actual contacts, commercial agreements, credentials or operational records. Private runtime behaviour remains an implementation gate.

The original source repository was not edited, and the independently developed co-op hub was not modified. The company is described as proposed; no incorporation, appointment, funding award or service agreement was executed.

## Remaining setup

The public repository already deploys through GitHub Actions; do not add a competing native build connection. Confirm source visibility for the command-centre repository. Implement and verify the private foundation against its documented acceptance criteria before entering real project records.
