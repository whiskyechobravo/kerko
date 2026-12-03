# Getting started

To install [Kerko], choose either a standard or a Docker installation. Just go
with the option you feel most comfortable with.

Before proceeding, make sure you know:

- Which Zotero library you want Kerko to connect to.
- Whether that is a personal library or a group library.
- The identifier of that library. [How to find
  it](config-params.md#zotero_library_id).
- The API key that Kerko should use to connect to zotero.org. [How to create
  one](config-params.md#zotero_api_key).
- The CSL style that Kerko should use for formatting references. [How to
  identify one](config-params.md#csl_style).


## Standard installation

This procedure requires that you have [Python] and [pip] on your computer.

1. Create a Python [virtual environment][venv] for holding Kerko and other
   required Python packages. The following command will create a folder called
   `venv` in your current working directory.

    ```bash
    python3 -m venv venv
    ```

2. Activate your new virtual environment.

    ```bash
    source venv/bin/activate
    ```

3. Install Kerko.

    ```bash
    pip install kerko[wizard]
    ```

    This will install the latest version of Kerko. To install version `x.y.z`
    instead of the latest, use:

    ```bash
    pip install kerko[wizard]==x.y.z
    ```

    The `[wizard]` part tells `pip` to also install extras that provide the
    command you will use next.

4. Generate an initial configuration for Kerko. The following command will ask
   you a few questions and then create a folder named `my_bibliography` in your
   current working directory.

    ```bash
    kerko startproject my_bibliography
    ```

    This new folder is your **instance folder**. By default, that is where Kerko
    will locate configuration and data files.

5. Go to your instance folder and ask Kerko to synchronize your data from
   zotero.org:

    ```bash
    cd my_bibliography
    kerko sync
    ```

    The first synchronization may take less than a minute for a small library or
    an hour or more for a large one. Because Zotero throttles API requests to
    prevent its servers from being overloaded, the process may sometimes appear
    to stall, but be patient and Kerko should eventually finish synchronization.

    Subsequent synchronizations are usually much faster because Kerko processes
    only items that are new, modified, or deleted.

    In production, this command is usually added to the crontab file for regular
    execution.

6. Run the Kerko web application:

    ```bash
    kerko run
    ```

7. Open <http://localhost:5000/> in your browser and explore the bibliography!

    Press ++ctrl+c++ in the terminal to stop the application.

    The configuration generated with `startproject` is minimal. Check the
    documentation, especially the sections on synchronization and configuration,
    to learn how to make the most of Zotero and Kerko. Don't miss the guide on
    using Zotero collections to drive a powerful faceted search interface!

!!! info "Running Kerko"

    To launch Kerko again in a future session, you will have to go to your Kerko
    instance folder and reactivate the virtual environment. The command sequence
    should look like:

    ```bash
    cd my_bibliography
    source ../venv/bin/activate
    kerko run
    ```

!!! warning "Not suitable for production"

    The `kerko run` command relies on Flask's built-in web server, which is not
    suitable for production. In production, run Kerko with a robust WSGI server,
    such as those recommended in the [Flask documentation][Flask production].


## Docker installation

**The Docker installation procedure has not been updated for this version.**


[Docker documentation]: https://docs.docker.com/
[Docker Engine]: https://docs.docker.com/engine/
[Flask production]: https://flask.palletsprojects.com/en/stable/deploying/
[Kerko]: https://github.com/whiskyechobravo/kerko
[pip]: https://pip.pypa.io/
[Python]: https://www.python.org/
[venv]: https://docs.python.org/3.15/tutorial/venv.html
