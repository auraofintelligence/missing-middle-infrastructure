# Reference systems and reuse decisions

Read-only cloud source review, 27 November 2026. These findings describe inspected code and documentation. Authenticated production behaviour and live databases were not tested. The co-op hub was changing during review.

| Reference | Reuse | Adapt or avoid |
| --- | --- | --- |
| PLFC members club | Familiar desks, server-side auth, separate read-only showcase, record versions, signed media changes, grant and handoff records | Single-club roles need organisation/site/package scopes; do not copy club data, accounts, identities or document blobs |
| P4A membership, onboarding-governance-gate-a | Scoped grants, explicit identities, response projections, linked workspaces, return navigation and fictional role previews | Main is behind the branch. Rehearsal-only actions are not a working publication service. Replace whole-state JSON storage with entity tables |
| Outreach CMS | Postcode/contact research, source dates, relationship stages, private/public separation, reviewed invitation drafts | Static website and separate Sheets workspace, not an authenticated application backend |
| Straddie Noticeboard | Allowlisted publication fields, outlet choice, timing, expiry and withdrawal | Browser-local draft export is not a private CMS. Require explicit outlet approval for every new publication |
| ready SET Co-op hub | Entity/site/community distinctions, formation records, versions, handover concept | Snapshot workspace organisation was not independent per-community access. Recheck current permissions with its maintainer; do not share databases |
| Cultural Intelligence Node | Local purpose, equipment/workload briefs, learning and permission concepts | Public brief tools are not the shared company backend |
| Joyful Responsible Abundance | Purpose, shared capacity, practical local control, separate contribution/money/outcome records | Reference and context link, not an identity or database dependency |

## Most useful source files

### PLFC

[Worker routing](https://github.com/auraofintelligence/PLFC-members-club/blob/main/worker/index.mjs), [account lifecycle](https://github.com/auraofintelligence/PLFC-members-club/blob/main/worker/accounts.mjs), [isolated showcase](https://github.com/auraofintelligence/PLFC-members-club/blob/main/worker/showcase.mjs), [desk navigation](https://github.com/auraofintelligence/PLFC-members-club/blob/main/public/club-access.js), [handoffs](https://github.com/auraofintelligence/PLFC-members-club/blob/main/worker/handoffs.mjs), [grant register](https://github.com/auraofintelligence/PLFC-members-club/blob/main/worker/grant-register.mjs), [social history](https://github.com/auraofintelligence/PLFC-members-club/blob/main/worker/social-campaign-history.mjs).

Use separate preparation, publication and sign-off responsibilities when ready SET supplies media services. Keep all-area technical administration distinct from the recorded authority for a contract or external release.

### P4A development branch

[Implementation matrix](https://github.com/auraofintelligence/p4a-membership/blob/onboarding-governance-gate-a/docs/ONBOARDING-GOVERNANCE-MATRIX.md), [scoped access](https://github.com/auraofintelligence/p4a-membership/blob/onboarding-governance-gate-a/src/scoped-access.mjs), [server response projection](https://github.com/auraofintelligence/p4a-membership/blob/onboarding-governance-gate-a/src/scoped-projection.mjs), [navigation](https://github.com/auraofintelligence/p4a-membership/blob/onboarding-governance-gate-a/public/workspace-navigation.mjs), [showcase](https://github.com/auraofintelligence/p4a-membership/blob/onboarding-governance-gate-a/src/showcase-worker.mjs), [pilot storage](https://github.com/auraofintelligence/p4a-membership/blob/onboarding-governance-gate-a/src/pilot-store.mjs).

Inspected branch snapshot: `593e2924a6813f7cf1c00931219c14b0b02d38c6`. Its recorded prior tests are evidence of prior source checks, not new validation in this review. Its role preview uses fictional fixtures, not live impersonation.

### Outreach and Noticeboard

[Outreach README](https://github.com/auraofintelligence/outreach-cms/blob/main/README.md), [public import allowlist](https://github.com/auraofintelligence/outreach-cms/blob/main/scripts/cms.py), [Noticeboard feed](https://github.com/auraofintelligence/straddie-noticeboard-cloudflare/blob/main/public/pilot-feed.js), [draft exporter](https://github.com/auraofintelligence/straddie-noticeboard-cloudflare/blob/main/public/submit.js).

Inspected Noticeboard snapshot: `21e3cd4e5246529a8ec07893ccf9acc4d607e958`. A public-source approval flag is publication metadata, not protection for operational records.

### Co-op and purpose references

[Cooperative network](https://github.com/auraofintelligence/ready-set-co-op-trust-hub/blob/main/cooperative-network.html), [formation snapshot](https://github.com/auraofintelligence/ready-set-co-op-trust-hub/blob/main/docs/FORMATION-GOVERNANCE-HUB.md), [governance API](https://github.com/auraofintelligence/ready-set-co-op-trust-hub/blob/main/docs/GOVERNANCE-API.md), [service handover guide](https://github.com/auraofintelligence/ready-set-co-op-trust-hub/blob/main/docs/SBT-TO-SETCO-HANDOVER.md), [node process](https://github.com/auraofintelligence/ready-set-co-op-cultural-intelligence-node/blob/main/process.html), [JRA capacity](https://auraofintelligence.github.io/joyful-responsible-abundance/capacity.html).

The co-op hub is under independent active development. Integrate through stable identifiers, explicit scope, accepted versions and acknowledged transfers. Reuse interface conventions while keeping authority and data separate.
