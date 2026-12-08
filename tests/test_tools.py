"""Tests for the sandboxed file tools. No model is called."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import main  # noqa: E402


def test_list_and_count_files():
    files = main.list_files()
    assert "project-info.txt" in files
    assert main.count_files() == len(files)
    assert files == sorted(files)


def test_read_file_inside_sandbox():
    assert main.read_file("project-info.txt")


def test_path_traversal_is_rejected():
    for bad in ("../main.py", "../../etc/passwd", "/etc/passwd"):
        result = main.execute_tool("read_file", {"filename": bad})
        assert result["ok"] is False, bad
        assert "not allowed" in result["content"] or "Tool error" in result["content"]


def test_tool_argument_validation():
    assert main.execute_tool("list_files", {"x": 1})["ok"] is False
    assert main.execute_tool("count_files", {"x": 1})["ok"] is False
    assert main.execute_tool("read_file", {})["ok"] is False
    assert main.execute_tool("read_file", {"filename": "  "})["ok"] is False
    assert main.execute_tool("read_file", "notes.txt")["ok"] is False
    assert main.execute_tool("delete_file", {})["ok"] is False


def test_list_files_tool_returns_json():
    result = main.execute_tool("list_files", {})
    assert result["ok"] and json.loads(result["content"]) == main.list_files()


def test_temporary_read_failure_is_retried_once(monkeypatch):
    monkeypatch.setattr(main, "SIMULATE_READ_FAILURE", True)
    result = main.execute_tool("read_file", {"filename": "project-info.txt"})
    assert result["ok"] is True


def test_missing_file_reports_error():
    assert main.execute_tool("read_file", {"filename": "nope.txt"})["ok"] is False
