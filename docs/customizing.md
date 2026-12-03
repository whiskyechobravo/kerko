# How to customize

Kerko provides many [configuration options](config-params.md), including
[custom templates](config-params.md#kerkotemplates).

For deeper customizations, consider creating plugins or a custom application.
Some Python knowledge and a willingness to explore the Kerko codebase are
required.


## Plugins

Kerko's built-in application includes a plugin system based on [Pluggy]. This
allows a great deal of extensibility without having to change the application.

In the Kerko repository, see `src/kerko/hooks.py` for the list of hooks that can
be implemented in plugins. Once a plugin that exposes a `kerko.plugins` entry
point in its `pyproject.toml` or `setup.py` file is installed, its hook
implementations will be automatically detected by the application upon startup.


## Custom applications

Kerko's built-in application is a thin layer that delegates most of its work to a
Flask blueprint (a [blueprint][Flask_blueprint] is a modular component for Flask
applications). For advanced customizations not possible with plugins, you can
replace the built-in application with your own and use the Kerko blueprint.

In the Kerko repository, you'll find the built-in application in
`src/kerko/app`. It should give you an idea of how to build an application that
uses the Kerko blueprint.


[Flask_blueprint]: https://flask.palletsprojects.com/en/latest/blueprints/
[Pluggy]: https://pluggy.readthedocs.io/en/stable/
