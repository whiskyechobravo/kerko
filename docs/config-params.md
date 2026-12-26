# Configuration parameters

This section describes most configuration parameters available in Kerko.

Unless indicated otherwise, all parameters are optional and will take a default
value if omitted from your configuration.

!!! note

    Flask and Flask extensions loaded by the application may provide additional
    configuration parameters that are not described in this manual. To find
    those, please refer to the documentation of the relevant package.

!!! warning "Changing the Kerko configuration can be disruptive"

    Any change to a Kerko configuration file requires restarting the application
    before the change takes effect.

    Moreover, some parameters have an effect on the structure of the cache or
    the search index that Kerko depends on. Changing this kind of parameter may
    require rebuilding the cache, the search index, or both. Refer to the
    parameter documentation to check whether additional actions are needed
    after a change.

!!! warning "Prefix your environment variables"

    Setting parameters in environment variables requires that you prefix their
    names with `KERKO_`. However, omit that prefix when setting the same
    parameter in a TOML file. See [environment variables] for details.

!!! tip "Be a minimalist, configure only what you need"

    If a parameter's default value works for you, omit it from your
    configuration file. This keeps the file smaller and easier to read, and
    leaves you with fewer settings to check when upgrading Kerko.

---

## `BABEL_DEFAULT_LOCALE`

The default language of the user interface.

Type: String <br>
Default value: `"en"`

---

## `BABEL_DEFAULT_TIMEZONE`

The timezone to use for user-facing times. Any timezone name from the [IANA
time zone database] should work.

Type: String <br>
Default value: `"UTC"`

---

## `CONFIG_FILES`

Specifies where to look for one or more TOML configuration files. The value must
be a semicolon-separated list of file paths.

Kerko processes files in the order listed, skipping those that do not exist. It
merges each file's parameters into the configuration loaded so far; values in
later files overwrite earlier values.

Paths may be absolute or relative. Relative paths are resolved from the
[`INSTANCE_PATH`](#instance_path).

Type: String <br>
Default value: `"config.toml;instance.toml;.secrets.toml"`

!!! warning "Environment variable only"

    This parameter cannot be set in a TOML file. Set it as an environment
    variable named `KERKO_CONFIG_FILES`. See [environment variables] for
    details.

---

## `DATA_PATH`

The data path specifies a directory where Kerko may store its cache, search
index, and file attachments. This may be provided as an absolute path or as a
relative path. If a relative path is given, it will be relative to
[`INSTANCE_PATH`](#instance_path).

Type: String <br>
Default value: `"data/kerko"`

---

## `INSTANCE_PATH`

The instance path specifies the main folder of your project. This is where Kerko
looks by default for configuration files. Other configuration parameters can use
paths relative to the instance path.

This parameter is **required**, and its value must be an **absolute path**.

Type: String <br>

!!! warning "Environment variable or command line option only"

    This parameter cannot be set in a TOML file. It should be set either by the
    `KERKO_INSTANCE_PATH` environment variable (see [environment variables] for
    details), or with the `--instance-path` command line option (see
    [command line options](synchronization.md#command-line-interface-cli) for
    details).

---

## `LOGGING_ADDRESS`

Address to send log messages to. Used only if `LOGGING_HANDLER` is set to
`"syslog"`.

Type: String <br>
Default value: `"/dev/log"`

---

## `LOGGING_FORMAT`

Log message format string, with %-style placeholders. Refer to the [Python
logging documentation] for allowed attributes.

Type: String <br>

---

## `LOGGING_HANDLER`

Logging handler to use. At this time, the sole allowed value is `"syslog"`. If
no value is set, the default handler will write to the default stream (usually
`sys.stderr`).

Type: String

---

## `LOGGING_LEVEL`

Severity of events to log. Allowed values are `"DEBUG"`, `"INFO"`, `"WARNING"`,
`"ERROR"`, and `"CRITICAL"`.

Type: String <br>
Default value: `"DEBUG"` if the application is running in debug mode, or
`"WARNING"` otherwise.

---

## `SECRET_KEY`

This parameter is required for generating secure tokens in web forms. It should
have a hard-to-guess value and should remain secret.

This parameter is **required** and has no default value.

Type: String

---

## `ZOTERO_API_KEY`

This parameter specifies your Zotero API key.

You can [create your API key on
zotero.org](https://www.zotero.org/settings/keys/new) (you must be logged in).

We recommend that you grant this API key only the strictly necessary permissions
for read-only access to your library.

Personal and group libraries have different API key options:

=== "Personal library"

    Enable **Allow library access**. Also enable **Allow notes access** unless
    you are certain you will not use Kerko features that rely on notes. If in
    doubt, enable notes access; otherwise, those features will not work. You can
    edit the key's permissions later.

=== "Group library"

    Select **Per group permissions** to restrict access to the chosen group, and
    make sure **Read Only** is selected. This grants read-only access to all
    items in that group, including notes.

This parameter is **required** and has no default value.

Type: String

---

## `ZOTERO_LIBRARY_ID`

The identifier of the Zotero library to get data from.

Finding your library ID:

=== "Personal library"

    For a personal library, use your **User ID**, which you can find on your
    zotero.org [Security settings](https://www.zotero.org/settings/keys) (you
    must be logged in).

=== "Group library"

    For a group library, use the **Group ID** found in the library's URL. For
    example, the Group ID in `https://www.zotero.org/groups/2348869/kerko_demo`
    is `"2348869"`.

This parameter is **required** and has no default value.

Type: String

---

## `ZOTERO_LIBRARY_TYPE`

The type of library to get data from: `"user"` for a personal library or
`"group"` for a group library.

This parameter is **required** and has no default value.

Type: String

---

## `kerko.bib_formats.*.`

Deprecated. Use [`kerko.export_formats.*`](#kerkoexport_formats).

---

## `kerko.export_formats.*.`

Bibliographic record download formats, where `*` is a format key.

The supported format keys are:

- `bibtex`
- `ris`

The configuration system does not allow adding new formats.

### `enabled`

Enable the format. If this is set to `false`, the format will not be available
through any download link.

Type: Boolean

!!! warning "Modifies the cache and the search index schema"

    Changing this parameter will require that you run the
    `kerko clean everything && kerko sync` command.
    See [synchronization commands] for details.

### `extension`

File extension of the downloadable file.

Type: String

### `help_text`

Description of the format, to show in the help window.

Type: String

### `label`

Label to use in the format selector.

Type: String

### `mime_type`

MIME type of the downloadable format.

Type: String

### `weight`

Relative position of the format in lists. Formats with low weights (small
numbers) rise above heavier ones (large numbers).

Type: Integer

---

## `kerko.breadcrumb.`

A breadcrumb is a navigational aid that displays the location of the current
page in relation to the structure of a website.

If the breadcrumb is enabled, it uses the
[`kerko.link_groups.breadcrumb_base`](#kerkolink_groups) parameter to define the
base links of the trail. Kerko dynamically appends one or more links based on
the current location within Kerko.

### `enabled`

Enable the breadcrumb.

Type: Boolean <br>
Default value: `true`

### `include_current`

Include the current page at the end of the breadcrumb trail. If set to `false`,
the breadcrumb trail will end with the parent page instead of the current page.

Type: Boolean <br>
Default value: `true`

### `text_max_length`

Maximum length for a breadcrumb item's text (in number of characters). If text
is to be truncated in the middle of a word, the whole word is discarded instead.
Truncated text will end with an ellipsis (...).

If set to `0`, no truncation will be applied.

Type: Integer <br>
Default value: `50`

### `text_max_length_leeway`

If the length of a breadcrumb item's text only exceeds
`kerko.breadcrumb.text_max_length` by this tolerance margin or less (in number
of characters), the text will not be truncated.

This parameter has no effect if `text_max_length` is set to `0` (no truncation).

Type: Integer <br>
Default value: `10`

---

## `kerko.facets.*.`

Facets to provide in the search interface, where `*` is a facet key. The facet
key is used internally by Kerko to identify the facet.

The default facets are:

- `item_type` (item types facet, enabled by default)
- `language` (item languages facet, disabled by default)
- `link` (items with links facet, disabled by default)
- `tag` (item tags facet, enabled by default)
- `year` (item years facet, enabled by default)

You may define additional facets. See [Defining custom facets based on Zotero collections].

!!! warning "Modifies the search index schema"

    Most of the `kerko.facets.*` parameters require that you run the
    `kerko clean index && kerko sync index` command after you have changed them.
    See [synchronization commands] for details.

### `collection_key`

Key of the Zotero collection to map the facet to. This must refer to a
**top-level collection** containing **at least one hierarchical level of
subcollections**. Each subcollection will be mapped to a filter under the facet,
if it contains at least one item that is not excluded through the
[`kerko.zotero.item_include_re`](#item_include_re) or
[`kerko.zotero.item_exclude_re`](#item_exclude_re) parameters.

This parameter has no default value and is **required** for facets whose
[`type`](#type) parameter is set to `"collection"`.

Type: String <br>

### `enabled`

Enable the facet.

Type: Boolean <br>
Default value: depends on which facet you are looking at.

### `filter_key`

Key to use in URLs when filtering with the facet.

Type: String <br>
Default value: depends on which facet you are looking at.

### `initial_limit`

Maximum number of filters to show by default under the facet. Excess filters
will be shown if the user clicks a "view more" button. A value of `0` means no
limit.

Type: Integer <br>
Default value: depends on which facet you are looking at.

### `initial_limit_leeway`

If the number of filters under the facet exceeds `initial_limit` by this
tolerance margin or less, all filters will be shown. A value of `0` means no
tolerance margin.

Type: Integer <br>
Default value: depends on which facet you are looking at.

### `item_view`

Show the facet on item view pages.

Type: Boolean <br>
Default value: depends on which facet you are looking at.

### `sort_by`

List of criteria used for sorting the filters under the facet. Allowed values in
this list are `"count"` and `"label"`.

Type: Array of strings <br>
Default value: depends on which facet you are looking at.

### `sort_reverse`

Reverse the sort order of the filters under the facet.

Type: Boolean <br>
Default value: depends on which facet you are looking at.

### `title`

Heading of the facet.

Type: String <br>
Default value: depends on which facet you are looking at.

### `type`

Type of facet. Determines the data source of the facet.

Allowed values are:

- `"collection"`: Use a Zotero collection as source.
- `"item_type"`: Use the item type as source.
- `"language"`: Use item Language field as source.
- `"link"`: Use item URL field as source.
- `"tag"`: Use Zotero tags as source.
- `"year"`: Use the item year field as source.

This parameter is **required** and has no default value.

Type: String

### `weight`

Relative position of the facet in lists. Facets with low weights (small numbers)
rise above heavier ones (large numbers).

Type: Integer <br>
Default value: depends on which facet you are looking at.

## `kerko.facets.language.`

The parameters in this section only apply to the `language` facet.

Source values for the language facet are extracted from the Language field of
Zotero items.

### `allow_invalid`

Allow values that are not found in the [pycountry] language database.

This parameter has an effect only if [`normalize`](#normalize) is set to `true`.

If this parameter is set to `true`, non-standard or badly entered language names
will be allowed to appear in the language facet. You may find that you have to
clean your data in Zotero if you wish to make the facet usable.

If this parameter is set to `false`, non-standard or badly entered language
names will be omitted from the language facet. The facet will only show
recognized languages but may give an incomplete picture of all the languages
present in your library.

Type: Boolean <br>
Default value: `true`

### `locale`

The locale to use when displaying language names in the language facet.
Translations are provided by [pycountry].

This parameter has an effect only if [`normalize`](#normalize) is set to `true`.

Type: String <br>
Default value: `"en"`

### `normalize`

Normalize language names using the [pycountry] language database.

When set to `true`, this parameter normalizes minor inconsistencies in your data
to prevent unwanted duplicates in the facet. For example, values such as `fr`,
`FR`, `fra`, `Fra`, `fre`, `fr-FR`, `fr-fr`, `fr-CA`, or `French` are all
grouped under the same `French` term. Normalization is case-insensitive, ignores
country or area codes, and recognizes:

- 3-letter ISO 639-3 language codes;
- 3-letter ISO 639-2 bibliographic (B) codes;
- 2-letter ISO 639-1 codes;
- English language names.

Terms not falling into any of the above categories will be considered invalid.
To choose what to do with invalid terms, see the
[`allow_invalid`](#allow_invalid) parameter.

For the best results with the `normalize` option, we recommend that you record
languages in Zotero using 2-letter ISO 639-1 codes (because they also happen to
be [supported by the Citation Style Language][CSL_locale]), or 3-letter [ISO
639-3] codes for languages not covered by ISO 639-1.

If `normalize` is set to `false`, item language values will be used verbatim. In
that case, the facet will work well if your language data is well controlled and
consistent.

Type: Boolean <br>
Default value: `true`

### `values_separator_re`

[Regular expression] to use for splitting the content of Zotero's Language field
into multiple languages, e.g., `en; de; it`. We do not necessarily recommend
recording multiple languages in the Language field, but in practice some people
do when describing multilingual resources.

Type: String <br>
Default value: `";"`

---

## `kerko.features.`

### `download_attachment_new_window`

Open attachments in new tabs. In other words: add the HTML `target="_blank"`
attribute to attachment links.

Type: Boolean <br>
Default value: `false`

### `download_item`

Provide a bibliographic record download button on item pages.

To configure the formats made available for downloading, see
[`kerko.export_formats`](#kerkoexport_formats).

Type: Boolean <br>
Default value: `true`

### `download_results`

Provide a bibliographic record download button on search results pages.

To configure the formats made available for downloading, see
[`kerko.export_formats`](#kerkoexport_formats).

Type: Boolean <br>
Default value: `true`

### `download_results_max_count`

Limit over which the record download button should be hidden from search results
pages.

Type: Integer <br>
Default value: `0` (i.e., no limit)

### `extra`

Show the content of the Extra field on item pages.

Depending on the export format, the content of the Extra field can appear in
downloaded records regardless of this parameter.

The content of the Extra field is always searchable, unless you set
`kerko.search_fields.zotero.extra.enabled` to `false` (see
[`kerko.search_fields.*`](#kerkosearch_fields)).

Type: Boolean <br>
Default value: `true`

### `open_in_zotero_app`

On item pages, show a button for opening the corresponding item in the Zotero
application (through a link using the `zotero://` protocol). If this parameter
is set to `true`, a user will still need to first enable the button from the
Preferences menu (which can be accessed from the footer of item pages and saves
the user's choices in browser cookies). For the link to work, the user must also
have the Zotero application installed, and have access to the Zotero library.
This feature is generally only useful to library editors and might confuse other
users, especially if your Zotero library is private. Thus you should probably
enable this option only if there is a strong need from the editors.

Type: Boolean <br>
Default value: `false`

### `open_in_zotero_web`

On item pages, show a button for viewing the corresponding item on zotero.org
(through a regular hyperlink). If this parameter is set to `true`, a user will
still need to first enable the button from the Preferences menu (which can be
accessed from the footer of item pages and saves the user's choices in browser
cookies). For the link to work, the user must also have access to the Zotero
library. This feature is generally only useful to library editors and might
confuse other users, especially if your Zotero library is private. Thus you
should probably enable this option only if there is a strong need from the
editors.

Type: Boolean <br>
Default value: `false`

### `print_item`

Provide a print button on item pages.

Type: Boolean <br>
Default value: `false`

### `print_results`

Provide a print button on search results pages.

Type: Boolean <br>
Default value: `false`

### `print_results_max_count`

Limit over which the print button should be hidden from search results pages.

Type: Integer <br>
Default value: `0` (i.e., no limit)

### `relations_initial_limit`

Number of related items to show above the "show more" link.

Type: Integer <br>
Default value: `5`

### `relations_links`

Show item links in lists of related items.

Enabling this only has an effect if at least one of the following variables is
also set to `true`: `kerko.features.results_attachment_links`,
`kerko.features.results_url_links`.

Type: Boolean <br>
Default value: `false`

### `results_abstracts`

Show abstracts on search result pages.

Type: Boolean <br>
Default value: `false` (i.e., hide abstracts)

### `results_abstracts_toggler`

Show a button letting users show or hide abstracts on search results pages.

Type: Boolean <br>
Default value: `true` (i.e., the toggle is displayed)

### `results_abstracts_max_length`

Truncate abstracts at the given length (in number of characters). If text is to
be truncated in the middle of a word, the whole word is discarded instead.
Truncated text will end with an ellipsis (...).

Type: Integer <br>
Default value: `0` (i.e., abstracts get displayed in their full length, without
any truncation)

### `results_abstracts_max_length_leeway`

If the length of an abstract only exceeds
`kerko.features.results_abstracts_max_length` by this tolerance margin or less
(in number of characters), it will not be truncated.

This parameter has no effect if `results_abstracts_max_length` is set to `0` (no
truncation).

Type: Integer <br>
Default value: `0` (i.e., no tolerance margin).

### `results_attachment_links`

Provide links to attachments in search results.

This parameter has no effect if `kerko.zotero.files` is set to `false`.

Type: Boolean <br>
Default value: `true`

### `results_url_links`

Provide links to online resources in search results (for items whose URL field
has a value).

Type: Boolean <br>
Default value: `true`

---

## `kerko.feeds.`

### `formats`

A list of syndication feed formats to publish.

If set to an empty array, no web feed will be provided. The only supported
format at this time is `"atom"`.

Type: Array of strings <br>
Default value: `["atom"]`

### `fields`

List of fields to retrieve for each feed item. Values in this list are keys
identifying fields defined in the `kerko_composer` object, and the list must
contain all fields that are used by the `kerko.templates.atom_feed` template.

You usually need to change the default list only when overriding the template
to display additional fields.

Note that some fields from the default list may be required by Kerko, and
removing those could cause crashes.

Type: Dictionary

### `max_days`

The maximum age (in days) of items included in web feeds. Kerko uses each item's
date field for this purpose; if no date is available, it uses the date the item
was added to Zotero.

Unless your goal is to promote recent literature only, you should probably keep
the default value.

Items without dates are treated as very recent so they are not excluded from
feeds. For the same reason, dates without a month or day are treated as if they
were in December or on the last day of the month, respectively.

Type: Integer <br>
Default value: `0` (i.e., no age limit)

---

## `kerko.link_groups.*.`

Link groups, where `*` is an arbitrary key used for identifying the group. Each
group is a list which must contain at least one link defined using one or more
of the sub-parameters described below.

Link groups can be used for navigation or anywhere hyperlinks are needed.
Templates can use the key to retrieve a desired link group.

Kerko provides default `navbar` and `breadcrumb_base` link groups. In TOML
format, these are defined as below (the double brackets indicate a list item):

```toml
[[kerko.link_groups.navbar]]
type = "endpoint"
endpoint = "kerko.search"
text = "Bibliography"

[[kerko.link_groups.breadcrumb_base]]
type = "endpoint"
endpoint = "kerko.search"
text = "Bibliography"
```

### `anchor`

Anchor to append to the endpoint's URL.

This optional parameter is only allowed when the [`type`](#type_1) parameter is
set to `"endpoint"`.

Type: String

### `endpoint`

Name of the endpoint within the application to use as the target of the link.
Use this for internal links. For example, the endpoint for the Kerko search page
is `"kerko.search"`.

This parameter is **required** if the [`type`](#type_1) parameter is set to
`"endpoint"` and has no default value.

Type: String

### `external`

Generate a full URL (with scheme and domain) for the endpoint instead of an
internal URL.

This parameter is only allowed when the [`type`](#type_1) parameter is set to
`"endpoint"`.

Type: Boolean <br>
Default value: `false`

### `new_window`

Open the link in a new tab.

Type: Boolean <br>
Default value: `false`

### `page`

Key of the page to use as the target of the link. That page must be defined in
[`kerko.pages.*`](#kerkopages).

This parameter is **required** if the [`type`](#type_1) parameter is set to
`"page"` (and cannot be used with other `type` values).

Type: String <br>

### `parameters`

Dictionary of parameters to pass to the endpoint. Unknown keys are appended to
the URL as query string arguments, like `?a=b&c=d`.

This optional parameter is only allowed when the [`type`](#type_1) parameter is
set to `"endpoint"`.

Type: Dictionary

### `scheme`

Protocol to use in the endpoint's URL.

This parameter is only allowed when the [`type`](#type_1) parameter is set to
`"endpoint"` and the [`external`](#external) parameter is set to `true`.

Type: String <br>
Default value: Same protocol as the current request

### `text`

Text to use for the link.

This parameter is **required** and has no default value.

Type: String

### `type`

Type of link being configured. Other parameters may or may not be available
depending on this value.

Allowed values are:

- `"endpoint"`: Link to an application page (served by a Flask endpoint).
- `"page"`: Link to a page defined in [`kerko.pages.*`](#kerkopages).
- `"url"`: Link to an arbitrary URL.

This parameter is **required** and has no default value.

Type: String

### `url`

URL of the external link.

This parameter is **required** if the [`type`](#type_1) parameter is set to
`"url"`.

Type: String

### `weight`

Relative position of the link in lists. Links with low weights (small numbers)
rise above heavier ones (large numbers). At equal weights, links are ordered
based on their order of appearance in the configuration.

Type: Integer <br>
Default value: `0`

---

## `kerko.meta.`

### `google_analytics_id`

A Google Analytics measurement ID, e.g., `"G-??????????"`.

If the value is not empty *and* Flask is not running in debug mode, then the
Google Analytics tag is inserted into the pages.

Type: String <br>
Default value: `""`

### `highwirepress_tags`

Embed [Highwire Press
tags](https://scholar.google.ca/intl/en/scholar/inclusion.html#indexing) into
the HTML of item pages. This should help search engines such as Google Scholar
index your items more accurately, but works only with book, conference paper,
journal article, report or thesis items.

Type: Boolean <br>
Default value: `true` (i.e., enabled).

### `title`

The title to display in web pages.

Type: String

### `url_path_prefix`

The prefix prepended to all the URL paths provided by Kerko. Must start with a
slash (`/`) character.

Type: String <br>
Default value: `/bibliography`.

---

## `kerko.pages.*.`

Simple content pages, where `*` is an arbitrary key you must choose to uniquely
identify the page. The content of the page will come from a Zotero standalone
note of your choosing.

The key can be used in [`kerko.link_groups.*`](#kerkolink_groups) tables to
define hyperlinks to the page.

### `path`

The path to use in the URL of the page. Must start with a slash (`/`) character.

Type: String <br>

### `item_id`

The Zotero item ID of the note to use as content for the page.

Type: String <br>

### `title`

The title of the page.

Type: String <br>

---

## `kerko.pagination.`

### `page_len`

The number of search results per page.

Type: Integer <br>
Default value: `20`

### `pager_links`

Number of pages to show in the pager (not counting the current page).

Type: Integer <br>
Default value: `4`

---

## `kerko.performance.`

### `whoosh_index_memory_limit`

Maximum memory (in megabytes) the Whoosh index writer will use for the indexing
pool. The higher the number, the faster indexing will be.

The actual memory used will be higher than this value because of interpreter
overhead (up to twice as much). Other operations performed by Kerko during
indexing also use memory. Although useful for tuning, this setting does not
allow you to control memory usage precisely.

Type: Integer <br>
Default value: 128

### `whoosh_index_processors`

Controls the number of processors Whoosh will use for indexing.

Note that when you use multiprocessing, the `whoosh_index_memory_limit`
parameter controls the amount of memory used by each process, so the actual
memory used will be `whoosh_index_memory_limit` × `whoosh_index_processors`.

Type: Integer <br>
Default value: 1

---

## `kerko.scopes.*.`

Keyword search scopes, where `*` is a scope key. The scope key is used
internally by Kerko to identify the scope. Scopes allow users to restrict the
search to some fields.

The default scopes are:

- `all`
- `creator`
- `fulltext`
- `metadata`
- `pubyear`
- `title`

You may define additional scopes.

To link fields to scopes, see [`kerko.search_fields.scopes`](#scopes).

### `breadbox_label`

Label to use when the scope appears in the breadbox, i.e. in the list of search
criteria.

### `enabled`

Enable the scope.

Type: Boolean

### `help_text`

Description of the scope, to show in the help window.

Type: String

### `selector_label`

Label to use in the scope selector.

Type: String

### `weight`

Relative position of the scope in lists. Scopes with low weights (small numbers)
rise above heavier ones (large numbers).

Type: Integer

---

## `kerko.search.`

### `fulltext`

Allow full-text search of PDF attachments.

Type: Boolean <br>
Default value: `true`

!!! tip

    To get consistent results with full-text search, see [Ensuring full-text
    indexing of your attachments in Zotero].

!!! tip

    When setting `kerko.search.fulltext` to `false`, it is recommended that you
    set `kerko.scopes.fulltext.enabled` and `kerko.scopes.metadata.enabled` to
    `false` as well. With full-text data unavailable, the `fulltext` scope is
    useless, and the `metadata` scope gives the same results as the `all` scope.

!!! warning "Modifies the cache and the search index"

    Changing this parameter will require that you run the
    `kerko sync --full` command. See [synchronization commands] for details.

### `result_fields`

List of item fields to retrieve for search results (most notably used by the
`kerko.templates.search_item` template).

Values in this list are keys identifying fields defined in the
`kerko.composer.Composer` instance. You usually need to change the default list
only when overriding the template to display additional fields.

Note that some fields from the default list may be required by Kerko, and
removing those could cause crashes.

Type: Array of strings <br>
Default value: `["id", "attachments", "bib", "coins", "data", "url"]`

### `whoosh_language`

The language of search requests.

As of this writing, Whoosh supports the following languages: ar, da, nl, en, fi,
fr, de, hu, it, no, pt, ro, ru, es, sv, tr. You may refer to Whoosh's source
code to get the list of supported languages (see `whoosh.lang.languages`) and
the list of languages that support stemming (see `whoosh.lang.has_stemmer()`).

Type: String <br>
Default value: `"en"`

!!! warning "Modifies the search index"

    Changing this parameter will require that you run the
    `kerko sync index --full` command.
    See [synchronization commands] for details.

---

## `kerko.search_fields.*.`

Searchable fields, where `*` is a field key. The default fields are grouped as
follows:

- `core.optional.*`: These fields have limited parameters. Their only allowed
  parameters are `boost`, `enabled`, and `scopes`.
- `core.required.*`: These fields cannot be disabled. Their only allowed
  parameters are `boost` and `scopes`.
- `zotero.*`: These fields derive directly from Zotero item fields and allow all
  field parameters.

The configuration system does not allow adding new fields.

!!! warning "Modifies the search index schema"

    Changing any of the `kerko.search_fields.*` parameters will require that you
    run the `kerko clean index && kerko sync index` command, unless you are only
    disabling a field or changing its `scopes` parameter.
    See [synchronization commands] for details.

### `analyzer`

Type of analysis to apply to the field value when building the search index.

Allowed values:

- `"id"`: Index the entire value of the field as one token.
- `"name"`: Apply standard tokenization and filtering, but without stemming.
- `"text"`: Apply standard tokenization, stemming and filtering.

Type: String

### `boost`

Scaling factor to apply to score when matches are found in the field.

Type: Float

### `enabled`

Enable the field.

Type: Boolean

### `scopes`

List of keyword search scopes that will exploit the field.

Allowed values are determined by [`kerko.scopes`](#kerkoscopes).

Type: Array of strings

---

## `kerko.sorts.*.`

Search results sorting options, where `*` is a sort option key.

The default sort options, ordered by default weight (in parentheses) are:

- `score` (0)
- `recently_added` (1)
- `date_desc` (10)
- `date_asc` (11)
- `author_asc` (20)
- `author_desc` (21)
- `title_asc` (30)
- `title_desc` (31)

The configuration system does not allow adding new sort options.

### `enabled`

Enable the sort option.

!!! tip

    If no further additions to the bibliography are expected, you may want to
    disable the "Recently added" sort option by setting the
    `kerko.sorts.recently_added.enabled` parameter to `false`.

Type: Boolean

### `label`

Label of the sort option.

Type: String

### `weight`

Relative position of the sort option in lists. Sort options with low weights
(small numbers) rise above heavier ones (large numbers).

The default sort option will be the one with the lowest weight.

Type: Integer

!!! tip

    Assign `kerko.sorts.score.weight` the lowest value of all sort options.
    Keyword searches will then automatically default to relevance score, while
    searches without keywords will default to the option with the next-lowest
    weight.

---

## `kerko.templates.`

Parameters in this group allow you to override Kerko's default templates with
your own.

Templates are searched in a `templates` directory under the
[`INSTANCE_PATH`](config-params.md#instance_path). If a template is not found
there, it is searched in the application's templates folder. If not found there,
it is then searched in the Kerko blueprint's templates folder.

### `search`

Path of the Jinja2 template to render for the search page with list of results.

Type: String <br>
Default value: `"kerko/search.html.jinja2"`

### `search_item`

Path of the Jinja2 template to render for the search page with a single
bibliographic record.

Type: String <br>
Default value: `"kerko/search-item.html.jinja2"`

### `item`

Path of the Jinja2 template to render for the bibliographic record view.

Type: String <br>
Default value: `"kerko/item.html.jinja2"`

### `atom_feed`

Path of the Jinja2 template used to render an Atom feed.

Type: String <br>
Default value: `"kerko/atom.xml.jinja2"`

### `layout`

Path of the Jinja2 template that is extended by the search, search-item, and
item templates.

Type: String <br>
Default value: `"kerko/layout.html.jinja2"`

### `base`

Path of the Jinja2 template that is extended by the layout template.

Type: String <br>
Default value: `"kerko/base.html.jinja2"`

---

## `kerko.zotero.`

### `attachment_mime_types`

List of allowed MIME types for attachments.

This parameter has no effect if `files` is set to `false`.

Type: Array of strings <br>
Default value: `["application/pdf"]`

!!! warning "Modifies the cache"

    Changing this parameter will require that you run the `kerko sync --full`
    command. See [synchronization commands] for details.

### `csl_style`

The citation style to use for formatting references.

Allowed values are either a file name (without the `.csl` extension) found in
the [Zotero Styles Repository] (e.g., `"apa"`) or the publicly accessible URL of
a remote CSL file. Make sure to use a valid CSL style name, otherwise
synchronization from Zotero will fail.

Type: String <br>
Default value: `"apa"`.

!!! warning "Modifies the cache and the search index"

    Changing this parameter will require that you run the
    `kerko clean everything && kerko sync` command.
    See [synchronization commands] for details.

### `batch_size`

Number of items to request on a single call to the Zotero API. Actual batch
sizes can get reduced based on responses received from the Zotero API.

Type: Integer <br>
Default value: `50` (this is the maximum currently allowed)

### `child_include_re`

[Regular expression] to use to include children (e.g., notes, attachments) based
on their tags. Any child which does not have a tag that matches this regular
expression will be ignored. If this value is empty (which is the default), all
children will be accepted unless `kerko.zotero.child_exclude_re` is set and
causes some to be rejected.

Type: String <br>
Default value: `""`

!!! warning "Modifies the search index"

    Changing this parameter will require that you run the
    `kerko sync index --full` command.
    See [synchronization commands] for details.

### `child_exclude_re`

[Regular expression] to use to exclude children (e.g., notes, attachments) based
on their tags. Any child that has a matching tag will be ignored. If this
parameter is empty, no children are excluded unless
`kerko.zotero.child_include_re` is set, in which case children without matching
tags are ignored. By default, any child with at least one tag that begins with
an underscore character (`_`) is rejected.

Type: String <br>
Default value: `"^_"`

!!! warning "Modifies the search index"

    Changing this parameter will require that you run the
    `kerko sync index --full` command.
    See [synchronization commands] for details.

### `files`

Enable file attachments. When set to `true`, Kerko downloads files from Zotero
and caches them locally. Whether end users can download files also depends on
these configuration parameters: `kerko.zotero.attachment_mime_types`,
`kerko.zotero.item_include_re`, and `kerko.zotero.item_exclude_re`.

Type: Boolean <br>
Default value: `true`

!!! warning "Modifies the cache and the search index"

    Changing this parameter will require that you run the `kerko sync --full`
    command. See [synchronization commands] for details.

### `item_include_re`

[Regular expression] to use to include items based on their tags. Any item which
does not have a tag that matches this regular expression will be ignored. If
this value is empty (the default), all items will be accepted unless
`kerko.zotero.item_exclude_re` is set, in which case some items may be rejected.

Type: String <br>
Default value: `""`

!!! warning "Modifies the search index"

    Changing this parameter will require that you run the
    `kerko sync index --full` command.
    See [synchronization commands] for details.

### `item_exclude_re`

[Regular expression] to use to exclude items based on their tags. Any item that
has a tag matching this regular expression will be excluded. If this value is
empty (the default), no items will be excluded unless
`kerko.zotero.item_include_re` is set, in which case items without a tag
matching the latter will be excluded.

Type: String <br>
Default value: `""`

!!! warning "Modifies the search index"

    Changing this parameter will require that you run the
    `kerko sync index --full` command.
    See [synchronization commands] for details.

### `locale`

The locale to use for Zotero API calls. This controls the language used for item
types, field names, creator types, and citation formatting.

Supported locales are listed under "locales" at https://api.zotero.org/schema.
Use a supported locale name; synchronization from Zotero will fail otherwise.

Note that some CSL styles are designed for a single language and may ignore this
parameter.

Type: String <br>
Default value: `"en-US"`

!!! warning "Modifies the cache and the search index"

    Changing this parameter will require that you run the `kerko sync --full`
    command. See [synchronization commands] for details.

### `max_attempts`

Maximum number of attempts for a Zotero API call that returns an error or fails
to respond.

Type: Integer <br>
Default value: `10`

### `max_concurrent_requests`

Maximum number of concurrent connections to the Zotero API. When the limit is
reached, new requests are queued until a connection finishes.

Type: Integer <br>
Default value: `20`

### `tag_include_re`

[Regular expression] to use to include tags. By default, all tags are accepted.

Note that record exports (downloads) always include all tags regardless of this
parameter, which only applies to information displayed by Kerko (exports are
generated by the Zotero API, not by Kerko).

Type: String <br>
Default value: `""`

!!! warning "Modifies the search index"

    Changing this parameter will require that you run the
    `kerko sync index --full` command.
    See [synchronization commands] for details.

### `tag_exclude_re`

[Regular expression] to use to exclude tags. The default value causes any tag
that begins with an underscore character (`_`) to be ignored by Kerko.

Note that record exports (downloads) always include all tags regardless of this
parameter, which only applies to information displayed by Kerko (exports are
generated by the Zotero API, not by Kerko).

Type: String <br>
Default value: `"^_"`

!!! warning "Modifies the search index"

    Changing this parameter will require that you run the
    `kerko sync index --full` command.
    See [synchronization commands] for details.

### `wait`

Time to wait (in seconds) between failed attempts to call the Zotero API. The
delay between attempts might increase based on responses received from the
Zotero API.

Type: Integer <br>
Default value: `2`

---

## `kerkoapp.proxy_fix.`

When an application is running behind a proxy server, WSGI sees the request as
coming from that server rather than the real client. Proxies may set
`X-Forwarded-` headers to allow the application to track where a request really
came from. This configuration parameter tells the application how many proxies
are in front of it, so it can determine which value to trust.

Enable this parameter **only** if the application is actually running behind a
proxy, and make sure you set the correct number of proxies.

Clients can fake the headers, so trusting values coming from clients is a
security issue.

Refer to [Tell Flask it is behind a proxy][Flask proxy] for details.

### `enabled`

Enable the proxy parameters.

All other `kerkoapp.proxy_fix` parameters are ignored unless this is set to
`true`.

Type: Boolean <br>
Default value: `false`

### `x_for`

Number of values to trust for `X-Forwarded-For`.

Type: Integer <br>
Default value: `1`

### `x_proto`

Number of values to trust for `X-Forwarded-Proto`.

Type: Integer <br>
Default value: `1`

### `x_host`

Number of values to trust for `X-Forwarded-Host`.

Type: Integer <br>
Default value: `0`

### `x_port`

Number of values to trust for `X-Forwarded-Port`.

Type: Integer <br>
Default value: `0`

### `x_prefix`

Number of values to trust for `X-Forwarded-Prefix`.

Type: Integer <br>
Default value: `0`


[CSL_locale]: https://github.com/citation-style-language/locales/wiki
[environment variables]: config-basics.md#environment-variables
[Ensuring full-text indexing of your attachments in Zotero]: config-guides.md#ensuring-full-text-indexing-of-your-attachments-in-zotero
[Defining custom facets based on Zotero collections]: config-guides.md#defining-custom-facets-based-on-zotero-collections
[Flask proxy]: https://flask.palletsprojects.com/en/2.3.x/deploying/proxy_fix/
[ISO 639-3]: https://iso639-3.sil.org/code_tables/639/data/all
[Python logging documentation]: https://docs.python.org/3/library/logging.html
[pycountry]: https://github.com/pycountry/pycountry
[IANA time zone database]: https://www.iana.org/time-zones
[Regular expression]: https://docs.python.org/3/library/re.html
[synchronization commands]: synchronization.md#command-line-interface-cli
[Zotero Styles Repository]: https://www.zotero.org/styles/
