import os
import sys
from collections.abc import Callable
from datetime import datetime
from importlib import import_module
from pathlib import Path
from typing import Any

import click
import tomli_w
import wrapt
from flask import current_app
from flask.cli import FlaskGroup, with_appcontext

from kerko.cache import delete_cache, sync_cache
from kerko.config_helpers import is_toml_serializable
from kerko.exceptions import KerkoError, except_raise
from kerko.index import delete_index, doc_count, sync_index
from kerko.lock import require_lock


@wrapt.decorator
def execution_time_logger(wrapped, _instance, args, kwargs):
    start_time = datetime.now()
    return_value = wrapped(*args, **kwargs)
    current_app.logger.info(_format_elapsed_time(start_time))
    return return_value


def _set_instance_path(
    ctx: click.Context,
    _param: click.Parameter,
    value: str | None,
) -> str | None:
    if value is not None:
        # Save environment variable.
        previous = os.environ.get("KERKO_INSTANCE_PATH")
        # Supersede environment variable with CLI parameter value.
        os.environ["KERKO_INSTANCE_PATH"] = value

        def restore() -> None:
            if previous is None:
                os.environ.pop("KERKO_INSTANCE_PATH", None)
            else:
                os.environ["KERKO_INSTANCE_PATH"] = previous

        # Restore environment variable once the command has completed.
        ctx.call_on_close(restore)
    return value


def _instance_path_option_kwargs() -> dict[str, Any]:
    return {
        "metavar": "PATH",
        "type": click.Path(exists=True, file_okay=False, resolve_path=True),
        "expose_value": False,
        "callback": _set_instance_path,
        "help": (
            "Path of the directory where Kerko may find configuration and data files. "
            "Takes precedence over the KERKO_INSTANCE_PATH environment variable."
        ),
    }


def instance_path_option(func: Callable[..., Any]) -> Callable[..., Any]:
    return click.option("--instance-path", **_instance_path_option_kwargs())(func)


@click.group()
def cli() -> None:
    """Run a Kerko subcommand."""


@cli.command(context_settings={"show_default": True})
@click.argument(
    "target",
    default="everything",
    type=click.Choice(["cache", "index", "everything"], case_sensitive=False),
)
@instance_path_option
@click.option(
    "--full/--incremental",
    default=False,
    help=("Force a full synchronization or let an incremental synchronization."),
)
@except_raise(KerkoError, click.Abort)
@with_appcontext
@require_lock
@execution_time_logger
def sync(target: str, full: bool) -> None:
    """Synchronize the cache and/or the search index."""
    if target in ["everything", "cache"]:
        sync_cache(full)
    if target in ["everything", "index"]:
        sync_index(full)


@cli.command(context_settings={"show_default": True})
@click.argument(
    "target",
    type=click.Choice(["cache", "index", "everything"], case_sensitive=False),
)
@instance_path_option
@click.option(
    "--files/--no-files",
    default=False,
    help="Whether to delete the file attachments.",
)
@with_appcontext
@require_lock
def clean(target: str, files: bool) -> None:
    """Delete the cache and/or the search index."""
    if target in ["everything", "cache"]:
        delete_cache(files)
    if target in ["everything", "index"]:
        delete_index(files)


@cli.command(context_settings={"show_default": True})
@instance_path_option
@except_raise(KerkoError, click.Abort)
@with_appcontext
def count() -> None:
    """
    Show the number of records available in the search index.

    The index is a flat, denormalized database where each item is grouped with
    its children in a single record. The search index count may have little to
    do with the number of items in the Zotero library.

    WARNING: This command is provided for development purposes only and may be
    modified or removed at any time.
    """
    click.echo(doc_count())


@cli.command(context_settings={"show_default": True})
@instance_path_option
@click.option(
    "--show-secrets/--hide-secrets",
    default=False,
    help="Whether to reveal secrets in the output.",
)
@with_appcontext
def config(show_secrets: bool) -> None:
    """
    Show the configuration in TOML format.

    Note that parameters that internally have 'None' values will be omitted
    because such values cannot be represented in TOML files.
    """

    def hide_secrets(d: dict):
        for k in d.keys():
            if k in ["SECRET_KEY", "ZOTERO_API_KEY"] or k.find("PASSWORD") >= 0:
                d[k] = "*****"

    def copy_serializable(obj: Any) -> Any:
        """
        Copy the object, with some twists.

        - Filter values that cannot be serialized as TOML.
        - Sort dicts by key.
        """
        if isinstance(obj, dict):
            new_dict = {}
            for k, v in sorted(obj.items()):
                new_v = copy_serializable(v)
                if new_v is not None:
                    new_dict[k] = new_v
            return new_dict
        elif isinstance(obj, list):
            new_list = []
            for v in obj:
                new_v = copy_serializable(v)
                if new_v is not None:
                    new_list.append(new_v)
            return new_list
        elif is_toml_serializable(obj):
            return obj

    serializable_config = copy_serializable(current_app.config)
    if not show_secrets:
        hide_secrets(serializable_config)
    click.echo(tomli_w.dumps(serializable_config))


@cli.command
@click.argument(
    "instance_folder",
    required=True,
    type=click.Path(exists=False, resolve_path=True),
)
def startproject(instance_folder: str) -> None:
    """Generate an initial config by answering a few prompts."""
    try:
        # Attempt to import optional dependencies.
        cookiecutter = import_module("cookiecutter.main").cookiecutter
        cookiecutter_exceptions = import_module("cookiecutter.exceptions")

        # Run cookiecutter with the 'startproject' template.
        template_path = Path(__file__).parent / "cookiecutters" / "startproject"
        try:
            cookiecutter(
                str(template_path),
                output_dir=instance_folder,
                extra_context={"__instance_path": instance_folder},
            )
        except cookiecutter_exceptions.CookiecutterException as e:
            msg = f"Could not create the instance folder.\n{e}"
            raise click.ClickException(msg) from e
    except ImportError as e:
        msg = (
            "This command requires extras that are not installed by default. "
            "Install them with the following command:\n"
            "    pip install kerko[wizard]"
        )
        raise click.ClickException(msg) from e


def _format_elapsed_time(start_time):
    elapsed_time = int(round((datetime.now() - start_time).total_seconds()))
    elapsed_min, elapsed_sec = elapsed_time // 60, elapsed_time % 60
    s = "Execution time:"
    if elapsed_min > 0:
        s += (" {n} minutes" if elapsed_min > 1 else " {n} minute").format(n=elapsed_min)
        s += (" {n:02} seconds" if elapsed_sec > 1 else " {n:02d} second").format(n=elapsed_sec)
    else:
        s += (" {n} seconds" if elapsed_sec > 1 else " {n} second").format(n=elapsed_sec)
    return s


class KerkoGroup(FlaskGroup):
    """A group of commands that includes both Flask's commands and Kerko's."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(
            name="kerko",
            add_default_commands=True,
            add_version_option=False,
            **kwargs,
        )
        # Append instance_path option to wrapped Flask commands.
        for command in self.commands.values():
            if not any(param.name == "instance_path" for param in command.params):
                command.params.append(
                    click.Option(
                        ["--instance-path"],
                        **_instance_path_option_kwargs(),
                    )
                )
        # Append commands from the present module.
        for command in cli.commands.values():
            self.add_command(command)

    def list_commands(self, ctx: click.Context) -> list[str]:
        # List the commands without loading the Flask app, so that `kerko --help` remains usable
        # even when the configuration is incomplete.
        return click.Group.list_commands(self, ctx)


def main() -> None:
    """
    Run the Kerko CLI.

    This injects a default value for FLASK_APP to use the application provided by Kerko. Thus, the
    'kerko' command works without the user setting a value for the FLASH_APP environment variable.
    """
    os.environ.setdefault("FLASK_APP", "kerko.app.wsgi:app")
    group = KerkoGroup()
    group.main(args=sys.argv[1:], prog_name="kerko")
