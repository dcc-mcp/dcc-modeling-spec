"""Keep the public install contract aligned with the CLI baseline."""

from pathlib import Path


def test_readme_documents_standard_cli_path():
    repository = Path(__file__).resolve().parents[1]
    readme = (repository / "README.md").read_text(encoding="utf-8")

    assert "## Install and enable" in readme
    for command in (
        "dccmcp --version",
        "dccmcp marketplace install dcc-modeling-spec --reload",
        "dccmcp load-skill modeling-spec --dcc-type maya",
        "dccmcp mcp tools list --url http://127.0.0.1:9765/mcp",
    ):
        assert command in readme
    assert "dcc-mcp-cli marketplace install dcc-modeling-spec --dcc maya" not in readme


def test_ci_core_baseline_is_current():
    repository = Path(__file__).resolve().parents[1]
    workflow = (repository / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")

    assert "dcc-mcp-core>=0.22.2,<1.0.0" in workflow
    assert "dcc-mcp-core>=0.20.11,<0.21.0" not in workflow
