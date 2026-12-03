# Synchronization

## About the synchronization process

Kerko synchronizes its data from Zotero in two steps:

1. Update a cache from your Zotero library.
2. Update a search index from the cache.

The cache is a mirror (or local copy) of your Zotero library. To build it, Kerko
uses the Zotero API to request items, collections, files and other data from the
library on zotero.org.

The search index is a database that is optimized for search. To build it, Kerko
reads data from the cache and structures it for the search index. No Zotero API
or network requests are made during this step.

On the first synchronization, Kerko fetches your entire Zotero library. This may
take some time if the library is large, but subsequent updates should complete
much faster because Kerko synchronizes the cache and updates the index
incrementally, processing only items that are new, modified, or deleted.

The existing search index remains available while Kerko updates the cache and
builds a new index. Users continue to see the old index during that process.
Once it is complete, Kerko makes the new index available all at once.

The cache and search index each maintain a directory of file attachments. The
index directory uses hard links to files in the cache, avoiding duplicate
storage while allowing each directory to be managed separately.

Some Kerko configuration changes require a full synchronization to apply them to
the cache, the search index, or both. Although both synchronization steps are
required to keep Kerko up to date with your Zotero library, you can sometimes
run either step on its own. For example, some configuration changes do not
affect the cache but require a full rebuild of the search index.

!!! note

    The synchronization process is unidirectional: Kerko pulls data from Zotero
    and never writes anything to your Zotero library.


## Command line interface (CLI)

Synchronization is managed using Kerko's command line interface. For Kerko
commands to work, there are a few requirements:

1. The command must be invoked in the context of its Python virtual environment.
2. Kerko must be told the path of the instance folder.

First, we'll look at how to meet these requirements, then review the
synchronization commands.


### Running commands within the virtual environment

Suppose your virtual environment is located in `/path/to/venv`. You can invoke
Kerko commands within that environment in either of two ways:

- Activating the virtual environment once per shell session:

    ```bash
    source /path/to/venv/bin/activate
    ```

    Then run one or more Kerko commands, such as:

    ```bash
    kerko --help
    ```

*OR*

- Invoking the command using its full path within the virtual environment:

    ```bash
    /path/to/venv/bin/kerko --help
    ```


### Telling Kerko the path of the instance folder

Kerko looks for its configuration in the instance folder. There are a few ways
for you to tell Kerko where to find it. The examples below assume that the
folder is at `/path/to/my_bibliography` and that the virtual environment has
been activated:

- Setting the `KERKO_INSTANCE_PATH` environment variable in a `.env` file:

    ```bash title="/path/to/my_bibliography/.env"
    KERKO_INSTANCE_PATH="/path/to/my_bibliography"
    ```

    Then running the Kerko command from the directory that contains `.env`:

    ```bash
    cd /path/to/my_bibliography
    kerko sync
    ```

    If you created your configuration with the `kerko startproject` command (see
    [Getting started](getting-started.md)), this is probably the most natural
    approach because the `.env` file has already been created in the instance
    folder for you .

*OR*

- Using the `--instance-path` command option:

    ```bash
    kerko sync --instance-path "/path/to/my_bibliography"
    ```

    The command can be invoked from any directory.

*OR*

- Exporting the `KERKO_INSTANCE_PATH` environment variable in the shell:

    ```bash
    export KERKO_INSTANCE_PATH="/path/to/my_bibliography"
    ```

    Then running the Kerko command, from any directory:

    ```bash
    kerko sync
    ```


### Synchronization commands

Some frequently used commands are:

`kerko --help`

: Lists all commands provided by Kerko.

`kerko sync`

: Synchronizes everything: the cache (from Zotero) and the search index (from
  the cache).

    !!! tip "Getting more detailed output"

        The `--debug` option may be used with any Kerko command to show more
        detail about what is happening during synchronization. For example:

        ```bash
        kerko --debug sync
        ```

`kerko sync --help`

: Shows help specifically about the `sync` command.

`kerko sync index`

: Synchronizes just the search index (from the cache).

    While this process runs, the Kerko web interface continues to use the
    preexisting search index (if any), and will automatically switch to the
    updated one after synchronization finishes.

`kerko sync index --full`

: Whenever possible, the synchronization process performs an incremental update
  of only the new, modified, or deleted items. Here, the `--full` option forces a
  full update of the search index, even if no items or only some items have
  changed since the previous update.

    This can be useful after changing configuration parameters that alter the
    data stored in the search index.

`kerko clean --help`

: Shows help about the clean command.

`kerko clean cache`

: Deletes just the cache. A subsequent execution of `kerko sync` will
  perform a full update from Zotero, but will not re-download all file
  attachments because `clean` preserves them by default.

    This does not affect the search index. Thus, if the index was built before
    `clean cache`, users will still be able to access the bibliography using the
    Kerko web interface.

`kerko clean index`

: Deletes just the search index. The bibliography will become unavailable to the
  Kerko web interface until the search index is synchronized again.

    Cleaning the search index is necessary after changing a configuration
    parameter that affects not just the data stored in the search index, but
    the structure (or schema) of the index. In that case, a simple
    `kerko sync index --full` would fail because it would try to use the schema
    from the previous configuration.

    The [configuration parameters documentation](config-params.md) indicates
    whether changing a given parameter requires a `clean` or a `sync --full`.
    If neither action is mentioned, you do not need to run `clean` or `sync`;
    restarting the application is sufficient for the change to take effect.

`kerko clean everything --files`

: Deletes all of Kerko's data: cache, search index, and file attachments.

`kerko config`

: Shows a consolidated view of all active configuration parameters, based on
  the configuration files that could be found, including the defaults provided
  by Kerko that may not have explicitly been configured.


## Monitoring data synchronization

Kerko provides a web API endpoint that you can use to monitor data
synchronization.

In the description below, `BASE_URL` should be replaced with the protocol,
domain, port, and Kerko URL path prefix that are relevant to your installation,
e.g., `https://example.com/bibliography`.

The web API endpoint is:

`BASE_URL/api/last-sync`

: Returns a JSON object with information about the last synchronization from
  Zotero. If no synchronization has been performed, the endpoint returns an
  empty JSON object; otherwise, the returned object contains the following
  values:

    `hours_ago`

    : Number of hours since the last sync.

    `when`

    : ISO 8601 date string with the date and time of the last sync.

    ```json title="Sample JSON output"
    {
      "hours_ago": 17.029,
      "when": "2023-05-24T11:10:29.093335-04:00"
    }
    ```
