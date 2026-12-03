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

Kerko translations are managed with [Babel].

The following commands should be executed from the root Kerko directory (the one
that contains `babel.cfg`), and the [virtual environment][venv] must have been
activated beforehand.

Create or update the PO template (POT) file. Replace `CURRENT_VERSION` with the
current Kerko version:

```bash
pybabel extract -F babel.cfg -o src/kerko/translations/kerko.pot --project=Kerko --version=CURRENT_VERSION --copyright-holder="Kerko Contributors" src/kerko
```

Create a new PO file (for a new locale) based on the POT file. Replace
`YOUR_LOCALE` with the appropriate language code, e.g., `de`, `es`, `fr`:

```bash
pybabel init -l YOUR_LOCALE -D kerko -i src/kerko/translations/kerko.pot -d src/kerko/translations
```

Update an existing PO file based on the POT file:

```bash
pybabel update -l YOUR_LOCALE -D kerko -i src/kerko/translations/kerko.pot -d src/kerko/translations
```

Compile MO files:

```bash
pybabel compile -l YOUR_LOCALE -D kerko -d src/kerko/translations --statistics
```

!!! tip "Contributing your translation"

    You are welcome to contribute your translation. See [Submitting a
    translation](contributing.md#submitting-a-translation). It is only thanks to
    user contributions that Kerko is available in multiple languages.


[Babel]: http://babel.pocoo.org
[venv]: https://docs.python.org/3.11/tutorial/venv.html
