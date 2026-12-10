"""
A Flask application that uses the Kerko blueprint.

This application may be used as-is, or serve as a starting template for a custom application.
"""

import os
import re
from pathlib import Path

from flask import Flask, render_template
from flask_babel import get_locale
from jinja2 import BaseLoader, FileSystemLoader
from werkzeug.utils import cached_property
from whitenoise import WhiteNoise

import kerko
from kerko.config_helpers import config_get, config_update, parse_config

from . import logging
from .config_helpers import KerkoAppModel, load_config_files
from .extensions import babel, bootstrap, plugin_manager


class KerkoApp(Flask):
    @cached_property
    def jinja_loader(self) -> BaseLoader | None:
        """Search templates relatively to the instance path first, then to the root path."""
        if self.template_folder is not None:
            return FileSystemLoader(
                [
                    Path(self.instance_path) / self.template_folder,
                    Path(self.root_path) / self.template_folder,
                ]
            )

        return None


def create_app() -> Flask:
    """
    Application factory.

    Explained here: http://flask.pocoo.org/docs/patterns/appfactories/
    """
    instance_path = (
        os.environ.get("KERKO_INSTANCE_PATH")
        # Deprecated in Kerko 1.4.0: KERKOAPP_INSTANCE_PATH
        or os.environ.get("KERKOAPP_INSTANCE_PATH")
    )
    if instance_path is None:
        msg = (
            "Instance path unknown. Set the KERKO_INSTANCE_PATH environment variable "
            "or use the --instance-path commandline option"
        )
        raise RuntimeError(msg)
    try:
        app = KerkoApp(
            __name__,
            instance_path=instance_path,
            instance_relative_config=True,
            static_url_path="/static",
            static_folder=Path(instance_path) / "static",  # TODO: STATIC_PATH config param? (R8541)
        )
    except ValueError as e:
        msg = f"Unable to initialize the application.\n{e}"
        raise RuntimeError(msg) from e

    # Initialize app configuration with Kerko's defaults.
    config_update(app.config, kerko.DEFAULTS)

    # Update app configuration from TOML configuration file(s).
    load_config_files(
        app,
        (
            os.environ.get("KERKO_CONFIG_FILES")
            # Deprecated in Kerko 1.4.0: KERKOAPP_CONFIG_FILES
            or os.environ.get("KERKOAPP_CONFIG_FILES")
        ),
    )

    # Update app configuration from environment variables.
    app.config.from_prefixed_env(prefix="KERKOAPP")  # Deprecated in Kerko 1.4.0: KERKOAPP prefix.
    app.config.from_prefixed_env(prefix="KERKO")

    # Validate configuration and save its parsed version.
    parse_config(app.config)

    # Validate extra configuration model and save its parsed version.
    if app.config.get("kerkoapp"):
        parse_config(app.config, "kerkoapp", KerkoAppModel)

    # Initialize the Composer object.
    app.config["kerko_composer"] = kerko.composer.Composer(app.config)

    register_middleware(app)
    register_extensions(app)
    register_blueprints(app)
    register_errorhandlers(app)

    return app


def register_middleware(app: Flask) -> None:
    # Setup WhiteNoise for serving static files.
    app.wsgi_app = WhiteNoise(
        app.wsgi_app,
        # Mark as immutable any file whose name contains a hash.
        immutable_file_test=lambda _, url: re.match(r"^.+\.[0-9a-f]{8}\.[a-z]+$", url),
        # Check file system on each request when in debug mode.
        autorefresh=app.config.get("DEBUG", False),
    )


def register_extensions(app: Flask) -> None:
    # Initialize Babel to use translations from both Kerko and the app. Config
    # parameters BABEL_DOMAIN and BABEL_TRANSLATION_DIRECTORIES may override
    # these defaults. When multiple translation directories are used, a domain
    # MUST be specified for each directory. Thus, both lists must have the same
    # number of items (separated by semi-colons).
    domains = f"{kerko.TRANSLATION_DOMAIN};messages"
    directories = f"{kerko.TRANSLATION_DIRECTORY};translations"
    babel.init_app(
        app,
        default_domain=domains,
        default_translation_directories=directories,
    )

    logging.init_app(app)
    bootstrap.init_app(app)
    plugin_manager.init_app(app)


def register_blueprints(app: Flask) -> None:
    # Setting `url_prefix` is required to distinguish the blueprint's static
    # folder route URL from the app's.
    app.register_blueprint(
        kerko.make_blueprint(),
        url_prefix=config_get(app.config, "kerko.meta.url_path_prefix"),
    )


def register_errorhandlers(app: Flask) -> None:
    def render_error(error):
        # If a HTTPException, pull the `code` attribute; default to 500.
        error_code = getattr(error, "code", 500)
        context = {
            "locale": get_locale(),
        }
        return render_template(f"kerkoapp/{error_code}.html.jinja2", **context), error_code

    for errcode in [400, 403, 404, 500, 503]:
        app.errorhandler(errcode)(render_error)
