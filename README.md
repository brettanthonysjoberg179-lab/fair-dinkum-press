# BrettApps Automation Workspace

BrettApps is a small-business automation workspace for AI-assisted digital products, publishing, outreach, racing analysis, and static web experiences. It is a collection of related tools and operating material—not a single Node.js application or deployable API.

## Start here

The repository is designed to be run from its root directory because many scripts use paths such as `data/`, `docs/`, `logs/`, and `outputs/`.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
python -m pytest
```

The test suite covers the stable, local Python modules. Some scripts are integrations with external services and require their own dependencies, credentials, and service configuration; do not run those as part of a routine test run.

## Repository map

| Path | Purpose |
| --- | --- |
| `scripts/agentkit/` | AgentKit workflows, webhooks, lead handling, and compliance checks |
| `scripts/autonomous/` | Local business-agent components and orchestration |
| `scripts/greetings/` | Greeting database and dispatch logic |
| `scripts/outreach/` | Outreach and campaign automation |
| `scripts/publishing/` | Product packaging, publishing, and storefront integrations |
| `scripts/racing/` | Australian racing form parsing, scoring, tips, and packaging |
| `scripts/seo/` | SEO research and content-generation utilities |
| `scripts/training/` | Model-training and dataset workflows |
| `scripts/utility/` | One-off operational helpers and service integrations |
| `tests/` | Local pytest tests for the maintained modules |
| `data/` | Schemas, configuration, fixtures, and small source datasets |
| `docs/` | Business material, compliance guidance, manuscripts, reports, and design plans |
| `web/` | Static landing pages, dashboards, and experiments |
| `assets/` | Source images and other reusable media |
| `outputs/` | Generated reports, packages, previews, and delivery artifacts |
| `dist/` | Distributable launch files |
| `logs/` | Runtime snapshots and operational logs |

## Common commands

Run the local tests:

```bash
python -m pytest
```

Run one focused test module:

```bash
python -m pytest tests/test_tip_generator.py -q
```

Run a script from the repository root:

```bash
python scripts/racing/formfav.py
```

Several files under `scripts/racing/` beginning with `test_` are manual API probes rather than unit tests. They make network requests and should be invoked explicitly when credentials and network access are available.

## Working conventions

- Run scripts from the repository root unless a script says otherwise.
- Keep reusable source code in the relevant `scripts/<area>/` directory and tests in `tests/`.
- Put generated files in `outputs/`; use dated subdirectories for recurring reports.
- Keep source documents in `docs/` and avoid hand-editing reports marked as generated.
- Store credentials in environment variables or an untracked `.env` file. Never commit API keys, tokens, customer data, or service responses that contain secrets.
- Treat publishing, email, payment, social, and webhook scripts as production actions. Review their inputs and run them deliberately.

## External services

Some utilities integrate with Gmail, Airtable, Composio, Cloudflare, Gumroad, Stripe, social platforms, and racing-data providers. Those integrations are intentionally not bundled into the baseline development setup. Install the dependency required by the specific script and configure its documented environment variables before use.

## Web and publishing artifacts

The `web/` directory contains the public static site, landing pages, dashboards, and prototypes. The GitHub Actions workflow in `.github/workflows/deploy-pages.yml` uploads `web/` to GitHub Pages. The site entry point is `web/index.html`, which routes visitors to the main storefront.

## Project status

This is an evolving workspace. The most dependable, locally testable areas are the modules covered by `tests/`, especially racing calculations, greetings, autonomous state, publishing logic, and compliance helpers. Integration scripts and older one-off utilities may reference services or directories that live outside this repository; verify those assumptions before operational use.
# agentforge
