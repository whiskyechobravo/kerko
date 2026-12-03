# Configuration basics

## Parameter styles

When looking at Kerko's configuration options, you will quickly notice two
styles of parameter names: uppercase and lowercase.

Uppercase names, such as `SECRET_KEY`, `ZOTERO_LIBRARY_ID`, `DATA_PATH`,
`BABEL_DEFAULT_LOCALE`, follow the usual convention for environment variables.
Most parameters from Flask or Flask extensions follow this convention. Kerko
uses uppercase names only for parameters that may be useful to set as
environment variables. Internally, these parameters are stored in a flat Python
dictionary.

Most of Kerko's parameters use lowercase names. They are also organized into a
hierarchy and are usually referenced using dot-separated paths. Examples include:
`kerko.features.results_abstracts`, `kerko.meta.title`,
`kerko.facets.item_type.enabled`. Internally, these parameters are stored in
nested Python dictionaries.

!!! note "Documentation convention"

    In this manual, we will generally refer to a hierarchical parameter using
    its full dot-separated path, for example `kerko.meta.title`, except when
    context makes repeating the full path redundant.

## Configuration methods

Kerko provides two ways to set configuration parameters:

1. As parameters in one or more TOML files.
1. As environment variables.

The above list is in ascending order of precedence. This means that a parameter
configured in a TOML file can be overridden by an environment variable.

We do not recommend configuring the same parameter in multiple places, as that
might quickly become confusing. However, a layered approach is useful to
implement the [Twelve-factor App](https://12factor.net/config) methodology.

TOML files are the preferred and most convenient way of configuring Kerko.
However, parameters like `KERKO_INSTANCE_PATH` (mandatory) and
`KERKO_CONFIG_FILES` (optional) can only be set through environment variables
because Kerko needs them in order to know, respectively, where the TOML files
are located, and which ones to load.

### TOML files

The [TOML syntax][TOML] allows organizing parameters under headers to avoid
repetition and make the configuration more readable. The following two examples
are equivalent ways of setting the `kerko.meta.title` parameter:

```toml title="TOML example 1"
kerko.meta.title = "My Awesome Bibliography"
```

```toml title="TOML example 2"
[kerko.meta]
title = "My Awesome Bibliography"
```

If headers are used in a TOML file, any top-level parameter must be set above
the first header:

```toml title="Correct TOML example"
ZOTERO_LIBRARY_ID = "123456"

[kerko.meta]
title = "My Awesome Bibliography"
```

```toml title="Incorrect TOML example"
[kerko.meta]
title = "My Awesome Bibliography"

ZOTERO_LIBRARY_ID = "123456"
```

By default, Kerko will look for a series of TOML files:

1. `config.toml`
1. `instance.toml`
1. `.secrets.toml`

Kerko processes the list in order, skipping files that do not exist. It merges
each file's parameters into the configuration loaded so far, and values in later
files override those set earlier.

This allows a layered configuration strategy where:

- `config.toml` contains general parameters that may be safely shared without
  compromising the security of the host system. It can be wise to manage this
  file in a code repository.
- `instance.toml` contains host-specific parameters that might refer to paths or
  systems that only exist on the host. This file is usually not put into a code
  repository. In a development environment, this file might be used to enable
  extra debugging and logging features. In a production environment, it might
  configure specific paths or proxy settings.
- `.secrets.toml` contains secrets (private parameters) that ought to be known
  only to the host, such as API keys. This file should never be distributed or
  added to a code repository.

You do not have to use all three files. One might, for example, use just
`config.toml` and `.secrets.toml`, and not create `instance.toml`.

You may replace the default list by setting the
[`KERKO_CONFIG_FILES`](config-params.md#config_files) environment variable.
Paths may be absolute or relative. Relative paths are resolved from the
[`INSTANCE_PATH`](config-params.md#instance_path).

In the example below, the default list is replaced with two file paths, one
relative and the other absolute:

```bash
KERKO_CONFIG_FILES="first_config.toml;/absolute/path/to/second_config.toml"
```

### Environment variables

Environment variable names must be prefixed with `KERKO_`. For example, the
parameter `SECRET_KEY` can be set in a TOML file, but must be referred to as
`KERKO_SECRET_KEY` when configured as an environment variable.

For hierarchical parameters, each dot separator (`.`) must be replaced by two
underscore characters (`__`). The `kerko.meta.title` parameter, for example,
becomes environment variable `KERKO_kerko__meta__title`. TOML files avoid such
conversions.

Note that Windows does not allow lowercase environment variable names.
Consequently, Windows users have no choice but to set lowercase parameters in
TOML files.

Environment variables may be set from various locations, in the following order:

1. In a `.flaskenv` file.
2. In a `.env` file.
3. In a file specified by the `--env-file` command line option.
4. As shell environment variables.

The above list is in ascending order of precedence: values from later sources
override values from earlier ones. Flask locates `.flaskenv` and `.env` files by
scanning directories upward from the current working directory. Refer to the
[Flask documentation][Flask_dotenv] for more details.

## Viewing the configuration

With configuration parameters potentially taking values from different sources
(default values, configuration files, environment variables), you may sometimes
want to verify the actual values taken by each parameter.

The command below shows a consolidated view of all active configuration
parameters, based on the configuration files that can be found, including the
defaults provided by Kerko that you might not have configured explicitly.

```bash
kerko config
```


[Flask_dotenv]: https://flask.palletsprojects.com/en/2.3.x/cli/#environment-variables-from-dotenv
[TOML]: https://toml.io/
