"""A link that is a token missing its `bd:` fails `bind` instead of passing as prose."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from typer.testing import CliRunner

from backcite import cli
from backcite.registry import Registry

runner = CliRunner()


def invoke(*args: str):
    return runner.invoke(cli.app, list(args))


@pytest.fixture
def token(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> str:
    monkeypatch.delenv(cli.HOME_ENV, raising=False)
    monkeypatch.delenv(cli.SESSION_ENV, raising=False)
    monkeypatch.chdir(tmp_path)
    Path("notes.md").write_text("Income rose eleven percent in the third quarter.\n")
    assert invoke("init").exit_code == 0
    assert invoke("ingest", "notes.md").exit_code == 0
    assert invoke("read", "notes", "p1", "--session", "s1").exit_code == 0
    with Registry.open(tmp_path) as registry:
        return next(a.token for a in registry.anchors_for_page("notes", 1) if a.kind == "chunk")


def test_bind_names_each_bare_link_and_exits_two(token: str) -> None:
    bare = token.removeprefix("bd:")
    Path("memo.md").write_text(f"[Income rose]({token}).\n\n[By eleven]({bare}) in [Q3]({bare}).\n")
    result = invoke("bind", "memo.md", "--session", "s1")
    assert result.exit_code == 2
    assert "bound 1 claim(s), 1 citation(s)" in result.stdout
    assert f"! uncited: {bare} — By eleven @" in result.stdout
    assert result.stdout.count("(line 3)") == 2
    assert f"({token}), then `backcite bind memo.md`" in result.stdout


def test_the_record_and_json_stdout_do_not_move(token: str) -> None:
    Path("memo.md").write_text(f"[Income rose]({token.removeprefix('bd:')}).\n")
    result = invoke("bind", "memo.md", "--session", "s1", "--json")
    assert result.exit_code == 2
    assert json.loads(result.stdout)["claims"] == []
    assert "! uncited:" in result.stderr


def test_render_warns_on_stderr_and_still_renders(token: str) -> None:
    Path("memo.md").write_text(f"[Income rose]({token.removeprefix('bd:')}).\n")
    invoke("bind", "memo.md", "--session", "s1")
    result = invoke("render", "memo.md")
    assert result.exit_code == 0
    assert result.stdout.strip() == "memo.backcite.html"
    assert "! uncited:" in result.stderr


def test_a_draft_with_only_ordinary_links_is_clean(token: str) -> None:
    Path("memo.md").write_text(f"[Income rose]({token}), see [site](https://example.com/p1.c1).\n")
    result = invoke("bind", "memo.md", "--session", "s1")
    assert result.exit_code == 0
    assert "uncited" not in result.output
