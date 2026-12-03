from pathlib import Path

from flask import Flask
from pydantic import BaseModel, ConfigDict, NonNegativeInt

from kerko.config_helpers import config_update, load_toml


class ProxyFixModel(BaseModel):
    model_config = ConfigDict(extra="forbid")

    enabled: bool = False
    x_for: NonNegativeInt = 1
    x_proto: NonNegativeInt = 1
    x_host: NonNegativeInt = 0
    x_port: NonNegativeInt = 0
    x_prefix: NonNegativeInt = 0


class KerkoAppModel(BaseModel):
    model_config = ConfigDict(extra="forbid")

    proxy_fix: ProxyFixModel | None = None


def load_config_files(app: Flask, path_spec: str | None):
    """
    Load configuration files from a semicolon-separated list of paths.

    Regardless of whether a file exists, files are loaded in sequential order.
    The parameters from each file get merged into the previously known
    configuration. If a given parameter was already set, its value is
    overwritten by the one from the later file.

    The default `path_spec` is `"config.toml;instance.toml;.secrets.toml"`.

    Paths may be absolute or relative. Relative paths are resolved from the
    instance path.
    """
    if not path_spec:
        path_spec = "config.toml;instance.toml;.secrets.toml"
    for path_item in path_spec.split(";"):
        path = Path(app.instance_path) / path_item.strip()
        if path.is_file():
            config_update(app.config, load_toml(path, logger=app.logger))
