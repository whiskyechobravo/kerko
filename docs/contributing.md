# Contributing

This section provides guidance on how to contribute to the Kerko project.


## AI-assisted contributions

Kerko is designed and maintained by humans. Every contribution is read and
reviewed by humans. People dedicate time and energy to advance the project. It
is rude and disrespectful to shove low-effort, careless work, because it puts
the burden of validation on the maintainers.

We ask you to:

- Write in your own words. We value hearing from you directly. If you are not
  fluent in English, you may use a conventional translation tool, but you do not
  need AI to "improve" your ideas. Perfection is not required; we are people
  working together, with all our ingenuity and quirks.
- Disclose your use of AI. State the tool you used and the extent that your
  contribution was AI-assisted.
- Understand what you submit. You should be able to explain what it does and how
  it works. If you cannot explain it, then share thoughtful, precise reports,
  descriptions or questions instead of AI-generated material you do not
  understand.
- Consider the social and environmental impacts of AI tools before using them.
  Fundamentally, Kerko is about advancing human knowledge, helping humans grow,
  and making the world a better place, in however small way we can. Ask yourself
  if your choice contributes to that.

This guidance applies to all types of contributions, including issues, pull
requests, tests, documentation, translations, reviews, and comments.


## Reporting issues

Before reporting an issue, please consider the following guidelines:

- Search existing [issues][issues] to see whether the same issue has already
  been reported or fixed.
- Describe what happened when you experienced the issue. Include the full
  traceback if an exception was raised.
- Describe what you expected to happen.
- If possible, include a minimal reproducible example to help others identify
  the issue.


## Making code changes

Clone the [Kerko repository][repo] into a local directory. Set up a [virtual
environment][venv], then install that local version of Kerko in the virtual
environment, including development and testing dependencies by running the
following commands from Kerko's root directory, i.e., where `pyproject.toml`
resides:

```bash
pip install -e .[dev,docs,tests,wizard]
pre-commit install
```


## Using the `flask` command

For debugging, it may sometimes be useful to run the `flask run` command instead
of `kerko run`. In that case, use the `--app` option:

```bash
flask --app kerko.app.wsgi --debug run
```

Refer to Flask's [debugging documentation][Flask_debugging] for more details.


## Running the tests

To run the test suite:

```bash
python -m unittest
```

To check code coverage as well, use these commands instead:

```bash
coverage run -m unittest
coverage report
```

To run the full test suite under different environments (using the various
Python interpreters available on your machine):

```bash
tox
```

!!! note

    Test coverage is still low. You are welcome to contribute new tests!


## Updating the test fixtures

Some tests rely on fixtures that were generated from actual Zotero libraries.
Each fixture is like a pre-built Kerko cache, allowing complex integration tests
to run without any connection to Zotero.

The sources for those fixtures are publicly accessible Zotero group libraries.
To rebuild the fixtures from zotero.org, use the following commands, replacing
`MY_ZOTERO_API_KEY` with your actual Zotero API key:

```bash
export ZOTERO_API_KEY=MY_ZOTERO_API_KEY
make fixtures
```

For more details about the test fixtures, including the URLs of the source
libraries:

```bash
make help
```

If you need to add items to a source library for new tests, you can:

1. Clone the source Zotero library;
2. Add your new item(s);
3. Temporarily set the fixture's library ID in the `Makefile` to the clone's ID;
4. Rebuild the fixture with `make`.

Each new test item must include a line in the form `KerkoTestID: MY-UNIQUE-ID`
in its `Extra` field, where `MY-UNIQUE-ID` is a unique key for that item. Tests
must use this key wherever they would normally use a Zotero item ID. This way,
tests will still pass if an item is copied to a different library and assigned a
different item ID.

For examples of such tests, look for test cases that inherit
`SyncIndexTestCase`.

Once your tests are implemented, we will be able to copy your new item(s) into
the original fixture library, update the fixtures, and the tests will pass.


## Running the pre-commit hooks

Pre-commit checks should be performed automatically whenever you perform a `git
commit`. If you wish to run the checks manually, use this command:

```bash
pre-commit run --all-files
```


## Working on the documentation

To start a local live-reloading documentation server:

```bash
mkdocs serve
```

Then view the documentation in your browser at <http://localhost:8000/>.


## Building the distribution package

When building the distribution package, a version number is dynamically
extracted from the Git repository. For an official release, the Git head
revision must be tagged prior to building the distribution package. When the
revision is not tagged, a development version number is derived from the
branch's most recent tag, with a suffix appended.

To check the version number that will be generated:

```bash
hatch version
```

To build the distribution package in sdist and wheel formats:

```bash
hatch build
```


## Submitting code changes

Pull requests may be submitted against [Kerko's repository][repo]. Please
consider the following guidelines:

- Before submitting, run the tests and make sure they pass. Add tests relevant
  to your change (those should fail if run without your patch).
- Use [Ruff](https://docs.astral.sh/ruff) to format Python code.
- If a Jinja2 template represents a page fragment or a collection of macros,
  prefix its file name with the underscore character.
- Update the relevant sections of the documentation.
- Include a string like "Fixes #123" in your commit message (where 123 is the
  issue you fixed). See [Closing issues using
  keywords](https://help.github.com/en/articles/closing-issues-using-keywords).


## Submitting a translation

Some guidelines:

- The PO file encoding must be UTF-8.
- The header of the PO file must be filled out appropriately.
- Every message in the PO file must be translated (not left blank), even when
  the translation is identical to the source text.

Please submit your translation as a pull request against [Kerko's
repository][repo], or by [e-mail][email] with the PO file attached (**do not**
paste its contents into the body of an e-mail, as this can introduce formatting
or encoding issues).


## Supporting the project

Maintaining an open source project, following up on issues, and helping others
use the system all require significant work. Hiring Kerko's original developers
can help make the project sustainable and ensure its continued support and
development.

Please [e-mail us][email] if you need professional support for Kerko, have a
feature request, want to prioritize an issue that matters to you, or if you like
our work and would like to hire us for an unrelated project.


[email]: mailto:kerko@whiskyechobravo.com
[Flask_CLI]: https://flask.palletsprojects.com/en/latest/cli/
[Flask_debugging]: https://flask.palletsprojects.com/en/stable/debugging/
[issues]: https://github.com/whiskyechobravo/kerko/issues
[repo]: https://github.com/whiskyechobravo/kerko
[venv]: https://docs.python.org/3.11/tutorial/venv.html
