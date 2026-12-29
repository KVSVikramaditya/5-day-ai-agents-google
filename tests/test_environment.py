"""Smoke tests verifying core course dependencies and repository layout."""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_core_dependencies_importable() -> None:
    import dotenv  # noqa: F401
    import google.adk  # noqa: F401
    import google.genai  # noqa: F401
    import mcp  # noqa: F401


def test_course_directory_structure_exists() -> None:
    expected_dirs = [
        "day-01-intro-to-agents",
        "day-02-tools-and-mcp",
        "day-03-sessions-and-memory",
        "day-04-observability-and-evals",
        "day-05-a2a-and-production",
        "capstone",
    ]
    for dirname in expected_dirs:
        day_dir = REPO_ROOT / dirname
        assert day_dir.is_dir(), f"Missing course directory: {dirname}"
        assert (day_dir / "README.md").is_file(), f"Missing README.md in {dirname}"
