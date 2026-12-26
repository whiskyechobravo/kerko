# How to deploy

Operating systems, hosting environments, and [WSGI servers] vary widely, so it
is difficult to provide universal deployment instructions.

The procedure for your specific environment should be similar to that of any
[Flask] application. Many guides on the web cover Flask deployment for different
environments, but the guide below includes Kerko-specific details.

If your environment differs from the one used here, this guide may still offer
useful hints.

Note that this guide is written with the assumption that you have already
installed and configured Kerko in a development or testing environment. If not,
check the [Getting started](getting-started.md) section first.


## Deploying on Ubuntu with nginx and Gunicorn

These instructions describe the steps and configurations required to get Kerko
running on an Ubuntu 24.04 or 26.04 web server, using [Gunicorn] as the WSGI
server and [nginx] as an HTTP server and reverse proxy.

1. Install some required packages, including Python 3:

    ```bash
    sudo apt install git nginx python3 python3-pip python3-venv
    ```

2. Create the user who will run the app:

    ```bash
    sudo groupadd --system kerko
    sudo useradd --gid kerko --shell /bin/bash --create-home --home-dir /home/kerko --groups www-data kerko
    ```

3. Switch to that user, create the Kerko instance folder (we'll call it
   `instance`), then go to that folder:

    ```bash
    sudo su kerko
    mkdir ~/instance
    cd ~/instance
    ```

4. Copy your existing general configuration file(s) to `~/instance`.
   Typically, this is just `config.toml`.

5. Create the `.env` file to set the absolute path to your instance folder:

    ```bash title="/home/kerko/instance/.env"
    KERKO_INSTANCE_PATH="/home/kerko/instance"
    ```

6. Create the `.secrets.toml` file with private parameters. You **must** set
   `SECRET_KEY` with a random string known only to this machine, and
   `ZOTERO_API_KEY` with a valid key. See [configuration
   parameters](config-params.md#zotero_api_key).

    ```toml title="/home/kerko/instance/.secrets.toml"
    SECRET_KEY = "MY_SECRET_KEY"
    ZOTERO_API_KEY = "MY_ZOTERO_API_KEY"
    ```

    Limit read access to `.secrets.toml` to just the `kerko` user:

    ```bash
    chmod 400 ~/instance/.secrets.toml
    ```

7. Create the `instance.toml` file with specific parameter values for this
   deployment:

    ```toml title="/home/kerko/instance/instance.toml"
    LOGGING_HANDLER = "syslog"

    # Adapt application for trusting headers set by proxies.
    # WARNING: Misconfiguring this can be a security issue.
    # Refer to the configuration parameters documentation.
    [kerkoapp.proxy_fix]
    enabled = true
    x_for = 1   # Trust value from 1 proxy, i.e., nginx, in front of the app.
    x_proto = 1
    x_host = 1
    x_port = 0
    x_prefix = 0
    ```

8. Still as user `kerko`, create and activate a Python virtual environment, and
   install Gunicorn and Kerko. Replace `x.y.z` with the desired Kerko version:

    ```bash
    python3 -m venv ~/venv
    source ~/venv/bin/activate
    pip install gunicorn
    pip install kerko==x.y.z
    ```

9. Still with `~/instance` as your current working directory, check paths in
   your configuration.

    ```bash
    kerko config|grep -E "(PATH)|(FILES)"
    ```

    Make sure all absolute paths are correct for this host. If not, edit the
    configuration.

10. With the configuration looking good, have Kerko retrieve data from your
    Zotero library:

    ```bash
    kerko sync
    ```

    The first synchronization may take less than a minute for a small library or
    an hour or more for a large one. Because Zotero throttles API requests to
    prevent its servers from being overloaded, the process may sometimes appear
    to stall, but be patient and Kerko should eventually finish synchronization.

    Subsequent synchronizations are usually much faster because Kerko processes
    only items that are new, modified, or deleted.

11. Configure a cron task that will periodically synchronize data from your
    Zotero library. Run the following command, again from the `kerko` user:

    ```bash
    crontab -e
    ```

    That will launch the default text editor. Add the following line at the end
    of the file, then save the file and exit the editor:

    ``` title="crontab"
    10 4 * * * nice -n 10 /home/kerko/venv/bin/kerko sync --instance-path /home/kerko/instance
    ```

    That line instructs cron to run the `sync` command once a day at 4:10 a.m.
    You may specify a different time, of course. The `nice` command will cause
    the synchronization process to gently relinquish its priority to other
    processes, should the server be busy at that time.

12. Exit from the `kerko` user's shell and return to the account with sudo
    privileges to proceed with the next steps.

13. Configure a socket that allows Gunicorn to communicate with nginx. Create
    the `/etc/systemd/system/kerko.socket` file with the following content:

    ``` title="/etc/systemd/system/kerko.socket"
    [Unit]
    Description=kerko socket

    [Socket]
    ListenStream=/run/kerko.sock

    [Install]
    WantedBy=kerko.target
    ```

14. Configure a service that will run Gunicorn. Create the
    `/etc/systemd/system/kerko.service` file with the following content:

    ``` title="/etc/systemd/system/kerko.service"
    [Unit]
    Description=kerko daemon
    Requires=kerko.socket
    After=network.target

    [Service]
    EnvironmentFile=/home/kerko/instance/.env
    ExecStart=/home/kerko/venv/bin/gunicorn \
        --name kerko \
        --user kerko --group www-data \
        --workers 4 \
        --log-level warning \
        --error-logfile - \
        --access-logfile - \
        --bind unix:/run/kerko.sock \
        kerko.app.wsgi:app
    ExecReload=/bin/kill -s HUP $MAINPID
    ExecStop=/bin/kill -s TERM $MAINPID
    PrivateTmp=true

    [Install]
    WantedBy=multi-user.target
    ```

15. Reload the systemd configurations, then enable and start the new service by
    running the following commands:

    ```bash
    sudo systemctl daemon-reload
    sudo systemctl enable kerko.socket
    sudo systemctl enable kerko.service
    sudo systemctl start kerko.socket
    ```

    You can check whether the socket is active with this command:

    ```bash
    sudo systemctl status kerko.socket
    ```

    If the status is `active (listening)`, verify that the socket activates the
    service:

    ```bash
    curl --unix-socket /run/kerko.sock localhost
    sudo systemctl status kerko.service
    ```

    The `curl` command should output some HTML, and the `systemctl` command
    should now show the Kerko daemon as `active (running)`.

    If either the socket or the service doesn't work, you might want to check
    for errors in the log:

    ```bash
    sudo journalctl --unit=kerko
    ```

16. Once all of the above works, configure nginx to pass requests to Gunicorn.
    Create the `/etc/nginx/sites-available/kerko.conf` file with the following
    content, replacing `example.com` with your actual domain name:

    ``` title="/etc/nginx/sites-available/kerko.conf"
    server {
        listen 80;
        server_name example.com;

        location / {
            proxy_redirect off;
            proxy_set_header Host $http_host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Host $server_name;
            proxy_set_header X-Forwarded-Proto $scheme;

            if (!-f $request_filename) {
                proxy_pass http://unix:/run/kerko.sock;
                break;
            }
        }
    }
    ```

    Enable the site by running the following command:

    ```bash
    sudo ln -s /etc/nginx/sites-available/kerko.conf /etc/nginx/sites-enabled/
    ```

    Have nginx test the configuration:

    ```bash
    sudo nginx -t
    ```

    If the command reports the configuration test as successful, reload nginx to
    make the configuration changes effective:

    ```bash
    sudo service nginx reload
    ```

If the DNS points to your server, you should now be able to view your Kerko site
at http://example.com!

The above configuration serves the application over HTTP. As with any website,
HTTPS is strongly recommended. To enable it, install a TLS certificate and
configure nginx to use it; configuring HTTPS is beyond the scope of this guide.

!!! warning "Changing the configuration can be disruptive"

    Any change to a configuration file requires restarting the application
    before the change takes effect.

    Moreover, some parameters have an effect on the structure of the cache or
    the search index that Kerko depends on. Changing this kind of parameter may
    require rebuilding the cache, the search index, or both. Refer to the
    [parameter documentation](config-params.md) to check whether any actions are
    required after a change.

    The commands below, for example, will stop Kerko, delete and rebuild both
    the cache and the search index, and then restart the application:

    ```bash
    sudo systemctl stop kerko.socket
    sudo -iu kerko bash -c 'cd /home/kerko/instance && /home/kerko/venv/bin/kerko clean everything && /home/kerko/venv/bin/kerko sync'
    sudo systemctl start kerko.socket
    ```

!!! tip "Making reproducible installs"

    In the above procedure, you have installed Kerko with `pip install kerko==x.y.z`.
    While this will install the specified version of Kerko, it will also install
    the *latest* version of all of Kerko's dependencies. These versions may be
    newer than those you tested before deployment and could introduce
    unexpected changes.

    Making reproducible builds is beyond the scope of this guide, but you can
    quickly pin the versions of all installed packages using `pip freeze`. In
    your development or staging environment, run the following command from your
    instance folder:

    ```bash
    pip freeze > requirements.txt
    ```

    That command pins the version number for each of the currently installed
    Python packages into a file named `requirements.txt`.

    When pushing your instance folder to the production server, make sure
    `requirements.txt` is included. Then, in your deployment procedure replace
    the `pip install kerko==x.y.z` command with this one:

    ```bash
    pip install -r ~/instance/requirements.txt
    ```

    That command installs the pinned version of each package.

    For more robust approaches, we recommend [pip-tools] or [uv].


## Submitting your sitemap to search engines

Kerko generates an [XML Sitemap] that can help search engines discover your
bibliographic records.

The path of the sitemap is `BASE_URL/sitemap.xml`, where `BASE_URL` should be
replaced with the protocol, domain, port, and Kerko URL path prefix that are
relevant to your installation, e.g.,
`https://example.com/bibliography/sitemap.xml`.

Different search engines may have different procedures for submitting sitemaps
([Google](https://developers.google.com/search/docs/advanced/sitemaps/build-sitemap#addsitemap),
[Bing](https://www.bing.com/webmasters/help/Sitemaps-3b5cf6ed),
[Yandex](https://yandex.com/support/webmaster/indexing-options/sitemap.html)).

However, a standard method is to add a `Sitemap` directive to a
`robots.txt` file served at the root of your site, to tell web crawlers where to
find your sitemap. For example, one might add the following line to
`robots.txt`:

```
Sitemap: https://example.com/bibliography/sitemap.xml
```

A `robots.txt` file can contain multiple `Sitemap` directives, so you can list
the Kerko sitemap alongside any others.



[Flask]: https://flask.palletsprojects.com/en/latest/deploying/
[Gunicorn]: https://gunicorn.org/
[nginx]: https://nginx.org/en/docs/
[pip-tools]: https://pip-tools.pypa.io/en/latest/
[uv]: https://docs.astral.sh/uv/
[WSGI servers]: https://flask.palletsprojects.com/en/latest/deploying/
[XML Sitemap]: https://www.sitemaps.org/
