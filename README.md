# DCC Modeling Spec

Cross-DCC specification, validation, and review workflow for Maya, Blender,
Houdini, and 3ds Max.

`modeling-spec` turns modeling intent into a strict v2 contract, validates typed
host measurements at declared stages, detects unusable PNG review captures, and
packages reference/capture sheets without scoring them.

## Install and enable

The official `dccmcp` CLI is the standard installation and activation path.
Install it from the [DCC-MCP CLI distribution](https://github.com/dcc-mcp/dcc-mcp-cli).
Older installations may provide `dcc-mcp-cli` as a compatibility alias; use the
same arguments with whichever name is available. Review the installer before
running it:

```sh
curl -fL https://raw.githubusercontent.com/dcc-mcp/dcc-mcp-cli/main/scripts/install-cli.sh -o install-cli.sh
cat install-cli.sh
sh ./install-cli.sh
```

```powershell
Invoke-WebRequest https://raw.githubusercontent.com/dcc-mcp/dcc-mcp-cli/main/scripts/install-cli.ps1 -OutFile .\install-cli.ps1
Get-Content -Raw .\install-cli.ps1
& .\install-cli.ps1
```

The installer places `dccmcp` in a user-local bin directory that is often not
on `PATH` (it prints a warning when that is the case). If you see that warning,
add the reported directory to your `PATH` and open a new terminal before
running any `dccmcp` command. Verify the install from a new terminal:

```sh
dccmcp --version
```

Windows users can also use `winget install --id DccMcp.DccMcpCli --exact`;
macOS users can use `brew tap dcc-mcp/tap && brew install dccmcp`. See the CLI
repository for release assets and platform details.

Install this skill pack from the marketplace, load it into a running adapter,
and confirm the typed tools are discoverable through the CLI:

```sh
dccmcp dcc-types
dccmcp marketplace search --query dcc-modeling-spec
dccmcp marketplace install dcc-modeling-spec --reload
dccmcp load-skill modeling-spec --dcc-type maya
dccmcp list
dccmcp search --dcc-type maya
```

`dccmcp list` shows live DCC instances; it takes no `--dcc-type` flag. Use
`dccmcp search` to check which typed tools are loaded for the target host.

To inspect the raw tool inventory over MCP, point the CLI at the adapter's
endpoint (the default is `http://127.0.0.1:9765/mcp`):

```sh
dccmcp mcp initialize --url http://127.0.0.1:9765/mcp
dccmcp mcp tools list --url http://127.0.0.1:9765/mcp
```

That MCP endpoint may expose only a small set of gateway workflow tools, so
`dccmcp search` is the authoritative check for the modeling tools loaded into
the adapter. Alternatively, connect an MCP client directly to the adapter's
MCP URL to see the complete host tool inventory.

Replace `maya` with `blender`, `houdini`, or `3dsmax` for the target adapter.
The skill tools are host-neutral; actual scene measurements come from the
adapter's typed host tools. This repository is a skill pack, so it is not
installed as a Python package.

## Agent workflow

1. Load `modeling-spec` and fetch a v2 template.
2. Fill parts, NEVER constraints, proportions, hierarchy/pivots, materials,
   priorities, uncertainties, and staged acceptance.
3. Pass the strict spec gate before building.
4. Build one stage with typed host tools and read back measured facts.
5. Pass the matching scene-vs-spec gate.
6. Package bounded PNG views for review and choose one correction action.

See [SKILL.md](skill/modeling-spec/SKILL.md) for the full contract and honest
boundaries.

## Validate

```powershell
python -m pytest -q
python -m ruff check skill tests
python -m ruff format --check skill tests
python -c "from dcc_mcp_core import validate_skill; r=validate_skill('skill/modeling-spec'); print(r); raise SystemExit(1 if r.has_errors else 0)"
```

## License

MIT. User references and scene assets retain their own licenses.

## PyPI status: not published

This repository is an **agent skill pack**, not a distributable Python package.
It contains no importable module under `src/` — the deliverable is the set of
markdown skill definitions under `skill/`, which agents load from the repository
or the skill marketplace rather than via `pip install`.

It is therefore intentionally **not published to PyPI**, and no release
workflow exists for that purpose.
