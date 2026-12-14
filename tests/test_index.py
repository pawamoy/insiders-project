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

"""Tests for package index authentication."""

from __future__ import annotations

from base64 import b64encode
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
from typing import TYPE_CHECKING
from unittest.mock import Mock

import pytest

from insiders import Index
from insiders._internal.clients import index as index_client

if TYPE_CHECKING:
    from pathlib import Path


@pytest.mark.parametrize("suffix", ["", "/", "/simple", "/simple/"])
@pytest.mark.parametrize("base_path", ["", "/repository/private"])
@pytest.mark.parametrize(
    ("username", "password"),
    [
        ("", ""),
        ("user", "password"),
        ("user+name@example.com/path", "p@ss:/?#% word"),
        ("user", ""),
    ],
)
def test_package_lookups(
    tmp_path: Path,
    suffix: str,
    base_path: str,
    username: str,
    password: str,
) -> None:
    """Look up versions with the supplied credentials and a normalized simple URL."""
    authorization = None
    if username or password:
        authorization = "Basic " + b64encode(f"{username}:{password}".encode()).decode()
    requests: list[tuple[str, str | None]] = []
    lookup_path = f"{base_path}/simple/example/"

    class PackageIndexHandler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            requests.append((self.path, self.headers.get("Authorization")))
            if self.headers.get("Authorization") != authorization:
                self.send_error(401)
                return
            if self.path != lookup_path:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b'<a href="example-1.0.0.tar.gz">example-1.0.0.tar.gz</a>')

    # Use a real local index so Unearth must decode and send the credentials.
    with HTTPServer(("127.0.0.1", 0), PackageIndexHandler) as server:
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
        thread.start()
        try:
            index = Index(
                url=f"http://127.0.0.1:{server.server_port}{base_path}{suffix}",
                git_dir=tmp_path / "sources",
                dist_dir=tmp_path / "distributions",
                username=username,
                password=password,
            )

            assert index.latest("example") == "1.0.0"
            assert index.exists("example", "1.0.0")
            assert not index.exists("example", "2.0.0")

            assert requests == [(lookup_path, authorization)] * 3
        finally:
            server.shutdown()
            thread.join()


@pytest.mark.parametrize(("username", "password"), [("", ""), ("user", "p@ss:/?#% word")])
def test_upload_credentials(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, username: str, password: str) -> None:
    """Pass unencoded credentials and the original repository URL to Twine."""
    twine_upload = Mock()
    monkeypatch.setattr(index_client, "upload", twine_upload)
    url = "https://packages.example.com/repository/private/"
    index = Index(
        url=url,
        git_dir=tmp_path / "sources",
        dist_dir=tmp_path / "distributions",
        username=username,
        password=password,
    )
    dist = tmp_path / "example-1.0.0.tar.gz"

    index.upload([dist])

    twine_upload.assert_called_once()
    settings, distributions = twine_upload.call_args.args
    assert settings.username == username
    assert settings.password == password
    assert settings.repository_config["repository"] == url
    assert distributions == [str(dist)]
