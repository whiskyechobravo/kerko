# Localization

This section is about adapting Kerko for specific regions or languages. For this
purpose, the main issues to consider are:

- The language of the user interface. Kerko defaults to English, but
  translations are available for other languages. To configure a language other
  than English, see
  [`BABEL_DEFAULT_LOCALE`](config-params.md#babel_default_locale). If no
  translation is currently available for the desired language, or if the
  existing translation needs to be updated, see [Translating
  Kerko](#translating-kerko) below.
- The timezone to apply when displaying times. To configure the timezone, see
  [`BABEL_DEFAULT_TIMEZONE`](config-params.md#babel_default_timezone).
- The locale used by Zotero, which determines the display names of fields, item
  types, and creator types, and can also affect citation formatting. To
  configure it, see [`kerko.zotero.locale`](config-params.md#locale).
- The language analysis applied by the Whoosh search engine. To configure this,
  see [`kerko.search.whoosh_language`](config-params.md#whoosh_language).


## Translating Kerko

Kerko translations are managed with [Babel] and use [gettext] message catalogs.

The following commands should be executed from the root Kerko directory (where
`pyproject.toml` is located), and the [virtual environment][venv] must have been
activated beforehand.

Create or update the PO template (POT) file. Replace `VERSION` with the current
Kerko version:

```bash
pybabel extract --version=VERSION
```

Create a new PO file (for a new locale) based on the POT file. Replace `LOCALE`
with the appropriate locale code, e.g., `de`, `es`, `fr`, `pt_BR`:

```bash
pybabel init -l LOCALE
```

Update an existing PO file based on the POT file:

```bash
pybabel update -l LOCALE
```

Compile a PO file into a MO file:

```bash
pybabel compile -l LOCALE
```

!!! tip "Use a gettext catalog editor"

    Once you have the PO file, the easiest way to edit translations is to use a
    *gettext catalog editor*.

!!! tip "Contributing your translation"

    You are welcome to contribute your translation. See [Submitting a
    translation](contributing.md#submitting-a-translation). It is only thanks to
    user contributions that Kerko is available in multiple languages.


[Babel]: http://babel.pocoo.org
[gettext]: https://en.wikipedia.org/wiki/Gettext
[venv]: https://docs.python.org/3.11/tutorial/venv.html
