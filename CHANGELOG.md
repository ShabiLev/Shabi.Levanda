# Changelog

All notable changes to the Shabi Levanda engineering portfolio are documented here.

## [2.0.0] - 2026-08-28

### Changed

- Repositioned the portfolio around Quality, Release, Data/SQL/BI, Automation and Applied AI.
- Reworked the four professional pillars and governed AI workflow without changing historical job titles.
- Expanded the ATS-readable CV with operational SQL Server, Metabase, MongoDB, reconciliation and Python data-workflow evidence.
- Replaced stale hard-coded experience counters with verified starting years.

### Added

- Canonical `data/verified-profile.json` claim registry with explicit publication exclusions.
- Deterministic CV PDF generator with one cross-platform WeasyPrint engine.
- Site/CV/PDF synchronization gate and PDF hyperlink validation.
- CI regeneration and committed-PDF drift check.

### Verification status

- Static, privacy, PDF and synchronization checks pass locally.
- Browser execution requires Chromium; GitHub Actions remains the required browser and accessibility gate.

## [1.1.0] - Release candidate

### Changed

- Redesigned the portfolio as a focused seven-section executive engineering landing page.
- Replaced the equal-weight six-project portal with three featured projects and four compact public showcases.
- Evolved the visual system toward a charcoal, gold and teal editorial direction with natural scrolling.
- Simplified leadership, experience and governed-AI content to remove repeated positioning.
- RC2 tightens the shared section rhythm to remove accidental viewport-sized whitespace.
- Rebuilt the English CV as a richer, intentionally structured two-page A4 document.
- Expanded the AI section across Prompt, Context, Agentic Engineering, Evaluation and Governance.
- Rewrote the Hebrew landing page and CWL Office case study as native Israeli technology copy, with scoped English terminology and corrected RTL/BiDi punctuation.

### Added

- Public-safe CWL Office case study with an explicit private-source confidentiality boundary.
- Working portfolio CV download in the Header, Hero and Contact sections.
- Auditable privacy-reviewed CV HTML source and provenance documentation.
- Approved public portrait treatment and repository-owned OpenGraph image.
- Responsive verification at 320, 375, 390, 430, 768, 1024, 1280 and 1440 pixels.
- Landing and case-study WCAG automated coverage, CV checks and recursive local-link/privacy scans.
- Authored Hebrew RTL landing and CWL Office case-study routes with reciprocal language navigation and hreflang metadata.
- Two-page PDF page-count, extracted-text, section-integrity and privacy regression checks.
- Structural layout assertions across English/Hebrew routes and a nine-width responsive matrix including 360px.
- Hebrew editorial regression coverage, unique project-link accessible names and an independent native-Hebrew editor GO gate.

### Release status

- Source release pending feature-branch review, exact-head CI and approval.
- Cross-repository production deployment is not included.

## [1.0.0] - 2026-08-14

### Added

- Premium static engineering-leadership portfolio with eleven content sections.
- Evidence-backed presentation of six public engineering projects.
- Responsive layouts for desktop, laptop, tablet and mobile viewports.
- Accessible navigation, focus treatment, reduced-motion support and semantic structure.
- Truthful resume blocker and verified public contact methods.
- pytest and Playwright browser quality gate with static placeholder and public-safety scans.
- GitHub Actions CI, architecture, strategy, quality-gate and release documentation.
- Central agent-platform project adapter at `.shabi/project.yaml`.

### Release boundary

- Source release approved for merge after exact-head CI passes.
- Cross-repository production deployment is not included.

## Publications hub (unreleased)

- Add English and Hebrew public links pages in the existing projects tree, with published LinkedIn posts, YouTube demos, public platform resources and professional profiles.
- Add prominent links from both existing homepages, preserving the portfolio, CV and existing project pages.
- Cover the exact public-link allowlist, bilingual navigation, responsive reflow and accessibility in the release test suite. The release workflow will continue to deploy only the verified canonical source.

## Public portfolio updates (unreleased)

- Add the third technical LinkedIn post (Obscura / False Green) and a separate bilingual community contribution linking merged external research PR #475, explicitly limited to synthetic research.
- Give the current public preview a direct call to action and distinguish it from the reference architecture, while preserving the existing portfolio and evidence limits.
- Extend the bilingual link allowlist and static regression checks; keep production deployment gated.
