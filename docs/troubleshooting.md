# Troubleshooting

## Internal Server Error (500) when trying to synchronize with Zotero

This error can occur for various reasons, but it often results from using an
invalid CSL style or an unsupported Zotero locale. Verify the [Zotero
parameters](config-params.md#kerkozotero) in your configuration.

## Gateway Time-out (504) when trying to synchronize with Zotero

This error sometimes occurs when Zotero's servers are busier than usual. Kerko
handles this by waiting briefly and then retrying failed requests, so you can
usually ignore timeout-related messages.

However, if timeouts prevent Kerko from completing synchronization, we recommend
adding the following settings to your configuration file:

```toml
kerko.zotero.batch_size = 20
kerko.zotero.max_attempts = 25
kerko.zotero.max_concurrent_requests = 5
kerko.zotero.wait = 5
```

## Configuration change has no effect

Restart the application. This is required for any configuration change to take
effect.

If the change still appears to have no effect after a restart, use the following
command to verify that the desired parameter value is actually being used:

```
kerko --debug config
```

If the parameter's value is not the expected one, check your configuration
files. If you are uncertain about which configuration files are being loaded by
the application, check the first few lines printed by the above command; these
list the [TOML files] in their loading order. Remember that a later file can
override values set in a previous one. If you are still unable to trace the
source of an incorrect parameter value, check your [environment variables].
Environment variables can override parameter values set in TOML configuration
files.

If, on the other hand, the parameter's value *is* the desired one, then review
the [documentation](config-params.md) for that parameter. Make sure you
understand the effect of the parameter value, and check for any notes or
warnings. Some parameters require a rebuild of the cache or the search index to
become effective.


[environment variables]: config-basics.md#environment-variables
[TOML files]: config-basics.md#toml-files
