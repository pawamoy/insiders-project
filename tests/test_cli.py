# SPDX-License-Identifier: ISC
#
# ISC License
#
# Copyright (c) 2023, Timothée Mazzucotelli and contributors
#
# Permission to use, copy, modify, and/or distribute this software for any
# purpose with or without fee is hereby granted, provided that the above
# copyright notice and this permission notice appear in all copies.
#
# THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
# WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
# MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
# ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
# WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
# ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
# OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.

"""Tests for the CLI."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from insiders import Index
from insiders._internal import cli, debug

if TYPE_CHECKING:
    from pathlib import Path


def test_main() -> None:
    """Basic CLI test."""
    assert cli.main([]) == 2


def test_show_help(capsys: pytest.CaptureFixture) -> None:
    """Show help.

    Parameters:
        capsys: Pytest fixture to capture output.
    """
    assert cli.main(["-h"]) == 0
    captured = capsys.readouterr()
    assert "insiders" in captured.out


def test_show_version(capsys: pytest.CaptureFixture) -> None:
    """Show version.

    Parameters:
        capsys: Pytest fixture to capture output.
    """
    assert cli.main(["-V"]) == 0
    captured = capsys.readouterr()
    assert debug._get_version() in captured.out


def test_show_debug_info(capsys: pytest.CaptureFixture) -> None:
    """Show debug information.

    Parameters:
        capsys: Pytest fixture to capture output.
    """
    assert cli.main(["--debug-info"]) == 0
    captured = capsys.readouterr().out.lower()
    assert "python" in captured
    assert "system" in captured
    assert "environment" in captured
    assert "packages" in captured


@pytest.mark.parametrize("command", ["add", "update"])
@pytest.mark.parametrize(
    ("configured", "overridden", "expected_credentials"),
    [
        (False, False, ("", "")),
        (True, False, ("config-user", "config-password")),
        (True, True, ("cli-user", "cli-password")),
    ],
)
def test_index_credentials(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    command: str,
    *,
    configured: bool,
    overridden: bool,
    expected_credentials: tuple[str, str],
) -> None:
    """Load index credentials from configuration, with command-line overrides."""
    config_file = tmp_path / "insiders.toml"
    config = '[index]\nurl = "https://packages.example.com"\n'
    if configured:
        config += 'username = "config-user"\npassword = "config-password"\n'
    config_file.write_text(config, encoding="utf8")
    monkeypatch.setattr("insiders._internal.config.DEFAULT_CONF_PATH", config_file)
    monkeypatch.setattr(cli.CommandMain, "_CONFIG", None)

    # Capture the index at the operation boundary without cloning or uploading.
    indexes: list[Index] = []

    def record_operation(index: Index, _repositories: str | list[str]) -> None:
        indexes.append(index)

    monkeypatch.setattr(Index, command, record_operation)
    args = [
        "index",
        command,
        "namespace/project",
        "--sources-directory",
        str(tmp_path / "sources"),
        "--distributions-directory",
        str(tmp_path / "distributions"),
    ]
    if overridden:
        args.extend(["--username", "cli-user", "--password", "cli-password"])

    result = cli.main(args)

    assert result == 0
    assert len(indexes) == 1
    assert indexes[0].url == "https://packages.example.com"
    assert (indexes[0].username, indexes[0].password) == expected_credentials
