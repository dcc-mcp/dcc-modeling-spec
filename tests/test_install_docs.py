"""Keep the public install contract aligned with the CLI baseline."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_readme_documents_standard_cli_path():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    assert "## Install and enable" in readme
    for command in (
        "dccmcp --version",
        "dccmcp marketplace install dcc-modeling-spec --reload",
        "dccmcp load-skill modeling-spec --dcc-type maya",
        "dccmcp list",
        "dccmcp search --dcc-type maya",
        "dccmcp mcp tools list --url http://127.0.0.1:9765/mcp",
    ):
        assert command in readme
    assert "dcc-mcp-cli marketplace install dcc-modeling-spec --dcc maya" not in readme
    # `list` has no --dcc-type flag in the CLI baseline.
    assert "dccmcp list --dcc-type" not in readme
    # Users must be told about the PATH/new-terminal requirement.
    assert "new terminal" in readme


def test_public_surface_has_no_internal_references():
    for name in ("README.md", "pyproject.toml"):
        content = (ROOT / name).read_text(encoding="utf-8")
        for marker in ("PIP-", "monica.woa.com", "01a0d880-"):
            assert marker not in content, f"{name} contains internal reference: {marker}"


def test_ci_core_baseline_is_current():
    workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")

    assert "dcc-mcp-core>=0.22.2,<1.0.0" in workflow
    assert "dcc-mcp-core>=0.20.11,<0.21.0" not in workflow
    # Python 3.9 needs a runner image whose tool cache still provides it.
    assert "ubuntu-24.04" in workflow
