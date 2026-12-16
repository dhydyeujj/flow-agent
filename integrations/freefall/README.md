# Optional Freefall integration (dry-run only)

Upstream: https://github.com/walidboulanouar/freefall
Pinned source revision: `df37774d3d7c7da9dc87eb2af8f74bdb2ba6e594` (MIT; retain upstream license and notices).

This adapter is independent of Flow Agent's existing generation, account, and credential paths. It exposes a scripted desktop planning demonstration for other Python agents, without allowing live clicks, typing, purchases, or publishing. It does not yet connect to Flow Agent's REST/MCP server. Demo output is not a real AI-generated plan.

## Local setup (no paid resources required for scripted demo)

On a compatible desktop, review the upstream source and dependency pins before installing:
```sh
git clone https://github.com/walidboulanouar/freefall.git
cd freefall
git checkout --detach df37774d3d7c7da9dc87eb2af8f74bdb2ba6e594
python3 -m venv .venv
.venv/bin/python -m pip install -e .
.venv/bin/freefall doctor
```
The source install requires Python 3.11+ and OS-dependent prerequisites. The official desktop app targets Apple silicon macOS 14+; Windows/Linux are preview. Follow upstream setup for those platforms. Use a dedicated desktop test account, without sensitive windows, because Freefall may capture the screen even in dry-run. Do not grant accessibility access unless needed and understood.

From the Flow Agent checkout:
```sh
python integrations/freefall/freefall_adapter.py /absolute/path/to/freefall/.venv/bin/freefall 'Inspect the demo screen'
python -m unittest discover -s integrations/freefall -p 'test_*.py'
```
No automatic installation, paid API, external HTTP endpoint, persistent agent, live mode, or model keys are configured. The adapter trusts the explicitly supplied installed executable. Do not accept executable paths from untrusted callers. Keep raw output local; it may contain screen-derived information. A future integration with Freefall MCP should use a least-privilege wrapper, dry-run enforced server-side, trusted local transport, and separate approval for live actions. Never expose the unrestricted MCP server to untrusted agents.
