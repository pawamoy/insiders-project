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

"""Generate the CLI reference in Markdown."""

import getpass
import re

import cappa
from cappa.help import ArgGroup

from insiders._internal.cli import CommandBacklog, CommandIndex, CommandMain, CommandProject, CommandSponsors


def _repl_config(match: re.Match) -> str:
    config_key = match.group(1).strip("`")
    config_attr = config_key.replace("-", "_").replace(".", "_")
    return f"[`{config_key}`][insiders._internal.config.Config.{config_attr}]"


def _render_parser(command: cappa.FinalCommand, title: str, heading_level: int = 1, *, recursive: bool = True) -> str:
    result = [f"{'#' * heading_level} **`{title}`**\n"]
    if command.help:
        result.append(f"> {command.help}\n")
    if command.description:
        result.append(f"{command.description}\n")

    for group in sorted(ArgGroup.collect(command), key=lambda group: group.name):
        name = group.name
        if name.lower() != "subcommands":
            result.append(f"{name.title()} | Description | Default")
            result.append("--- | --- | ---")
        for field_group in group.field_groups:
            if field_group.subcommand is not None:
                for option in field_group.subcommand.available_options():
                    title = option.real_name()
                    if recursive:
                        result.append(_render_parser(option, title, heading_level + 1, recursive=True))
                continue

            for arg in field_group.args or []:
                line = ""
                if name.lower() != "arguments":
                    opts = [f"`{opt}`" for opt in arg.names()]
                    line += f"`{arg.field_name}`" if not opts else ", ".join(opts)

                line += f" `{arg.value_name.upper()}`" if arg.num_args.n else ""
                line += f" | {arg.help} | "
                default = arg.show_default.format_default(
                    arg.default,
                    default_format="{default}",
                )
                if default:
                    default = re.sub(r"(`(backlog|index|project|sponsors)\.[^`]+`)", _repl_config, default)
                    line += default
                result.append(line)
        result.append("")

    return re.sub(rf"\b{re.escape(getpass.getuser())}\b", "user", "\n".join(result))


def render_cli(command: str, *, recursive: bool = True) -> str:
    dataclass = {
        "insiders": CommandMain,
        "backlog": CommandBacklog,
        "index": CommandIndex,
        "project": CommandProject,
        "sponsors": CommandSponsors,
    }[command]
    cappa_command = cappa.collect(dataclass, help=False, completion=False)
    return _render_parser(cappa_command, command, recursive=recursive)
