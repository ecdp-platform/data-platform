"""Smoke tests for the repository layout and its safety rules.

These run in CI on every pull request. Real pipeline tests are added next to the code they test.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_project_folders_exist():
    for folder in ["infra", "databricks", "powerbi", "tests", "docs/adr", ".github/workflows"]:
        assert (ROOT / folder).is_dir(), f"missing folder: {folder}"


def test_gitignore_blocks_secrets_and_terraform_state():
    ignored = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
    for pattern in ["*.tfstate", "*.tfvars", ".env", ".terraform/"]:
        assert pattern in ignored, f".gitignore must contain {pattern}"


def test_codeowners_and_pr_template_exist():
    assert (ROOT / ".github" / "CODEOWNERS").is_file()
    assert (ROOT / ".github" / "pull_request_template.md").is_file()
