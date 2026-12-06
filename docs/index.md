# Introduction

[Kerko] is a web application that can provide a user-friendly search and
browsing interface for a bibliography that is managed with the [Zotero]
reference manager.

The combination of Kerko and Zotero gives you the best of both worlds: a rich
but easy-to-use web interface for end users of the bibliography, and a
well-established and powerful reference management tool for individuals or teams
working on the bibliography's content.

## How it works

A Kerko-powered bibliography is managed in Zotero, with its data stored on
zotero.org. References can reside in a group library, where multiple users can
collaborate, or in a personal library. Kerko is an application installed on a
web server. It maintains a search-optimized copy of the Zotero library. When
users interact with the web application, Kerko retrieves all required data from
this search index, without contacting zotero.org directly. A scheduled task uses
the [Zotero Web API][Zotero_web_api] to retrieve the latest data from zotero.org
and updates the search index.

Kerko is implemented in [Python] with the [Flask] framework and offers many
configuration options for adapting it to your project. You can customize its
appearance with [Jinja][Jinja2] templates that partially or fully override the
defaults. For deeper customizations, you can write plugins in Python, or build a
custom application. Kerko is designed as a modular component for Flask, so you
can integrate your Kerko-powered bibliography into a larger Flask application
with little effort.

## Demo site

A [demo site][Kerko_demo] is available for you to try. You may also view the
[Zotero library][Zotero_demo] that contains the source data for the demo site.

## Sites using Kerko

Here are some sites that are powered by Kerko:

- [Bibliographie francophone sur l’archivistique](https://bibliopiaf.ebsi.umontreal.ca/)
- [Bibliographie sur l’histoire de Montréal](https://bibliographies.uqam.ca/bhm/)
- [Bibliothèque de l’Observatoire FORCES-Santé](https://bibliotheque.forces-sante.ca/)
- [Community Knowledge Open Library on English-Speaking Quebec](https://ckol.quescren.ca/)
- [Gaius : Conception et évaluation d’un nouveau modèle d’indexation de la documentation juridique - Bibliographie](https://gaius.ebsi.umontreal.ca/bibliographie/)
- [Lipedema Foundation LEGATO Lipedema Library](https://library.lipedema.org/)
- [Rights and Records Knowledge Base](https://rightsandrecords.ica.org/)
- [Transitional Justice Evaluation Tools Reference Library](https://library.transitionaljusticedata.org/)

!!! question "Are you using Kerko?"

    If you would like to add your Kerko-powered site to this list, please
    [e-mail us][Kerko_email] or submit a pull request.

## Features

The main features provided by Kerko are:

- **Faceted search interface**: allows exploration of the bibliography both in
  search mode and in browsing mode, potentially suiting different user needs,
  behaviors, and abilities. For example, users with a prior idea of the topic or
  expected results may enter keywords or a more complex query in a search field,
  while those who wish to become familiar with the content of the bibliography
  or discover new topics may choose to navigate along the proposed facets, to
  narrow or broaden their search. Since both modes are integrated into a single
  interface, it is possible to combine them.
- **Keyword search** features:
    - Boolean operators:
        - `AND`: matches items that contain all specified terms. This is the
          default relation between terms when no operator is specified, e.g.,
          `a b` is the same as `a AND b`.
        - `OR`: matches items that contain any of the specified terms, e.g.,
          `a OR b`.
        - `NOT`: excludes items that match the term, e.g., `NOT a`.
        - Boolean operators must be specified in uppercase and may be translated
          in other languages.
    - Logical grouping (with parentheses), e.g., `(a OR b) AND c`.
    - Sequence of words (with double quotes), e.g., `"a b c"`. The default
      difference between word positions is 1, meaning that an item will match if
      it contains the words next to each other, but a different maximum distance
      may be selected (with the tilde character), e.g., `"web search"~2` allows
      up to 1 word between `web` and `search`, meaning it could match `web site
      search` as well as `web search`.
    - Term boosting (with the caret), e.g., `faceted^2 search browsing^0.5`
      specifies that `faceted` is twice as important as `search` when computing
      the relevance score of results, while `browsing` is half as important.
      Boosting may be applied to a logical grouping, e.g., `(a b)^3 c`.
    - Keyword search is case-insensitive, accents are folded, and punctuation is
      ignored. To further improve recall (albeit at the cost of precision),
      stemming is also performed on terms from most text fields, e.g., title,
      abstract, notes. Stemming relieves the user from having to specify all
      variants of a word when searching, e.g., terms such as `search`,
      `searches`, and `searching` all return the same results. The [Snowball]
      algorithm is used for that purpose.
    - Full-text search: the text content of PDF attachments can be searched.
    - Scope of search: users may choose to search everywhere, in
      author/contributor names, in titles, in publication years, in all fields
      (i.e., in metadata and notes), or in documents (i.e., in the text content
      of attachments). Plugins can provide additional choices.
- **Faceted browsing**: allows filtering by topic (Zotero tag), resource type
  (Zotero item type), publication year, or resource language. You can also
  define additional facets [modeled on collections and
  subcollections](config-guides.md#defining-custom-facets-based-on-zotero-collections).
  Any top-level collection can be selected to become a facet, and subcollections
  become hierarchical subdivisions in that facet. Because any item in Zotero can
  be assigned to multiple collections, you can design a [faceted
  classification].
- **Relevance scoring**: provided by the [Whoosh] library and based on the
  [BM25F] algorithm, which determines how important a term is to a document in
  the context of the whole collection of documents, while taking into account
  its relation to document structure (in this regard most fields are neutral,
  but the score is boosted when a term appears in specific fields, e.g., DOI,
  ISBN, ISSN, title, author/contributor). Any keyword search asks the question
  "how well does this document match this query clause?", which requires
  calculating a relevance score for each document. Filtering with facets, on the
  other hand, has no effect on the score because it asks "does this document
  match this query clause?", which leads to a yes or no answer.
- **Sort options**: by relevance score (only applicable to keyword search), by
  recently added, by publication date, by author, by title. Plugins can provide
  additional choices.
- **Citation styles**: any style from the [Zotero Style
  Repository][Zotero_styles], or a custom style defined in the [Citation Style
  Language][CSL] and accessible by URL.
- **Language support**: the default language of the user interface is English,
  but [some translations][Kerko_translations] are provided. You can create
  additional translations using gettext-compatible tools (see [Translating
  Kerko](localization.md#translating-kerko)). Note you should also consider the
  locales supported by the [Zotero Data Schema][Zotero_schema] (it provides
  names for the fields, item types, and creator types displayed by Kerko), and
  language analysis supported by the underlying Whoosh search engine (ar, da,
  nl, en, fi, fr, de, hu, it, no, pt, ro, ru, es, sv, tr).
- **Semantic markup**: pages generated by Kerko embed HTML markup that can be
  detected by web crawlers (helping the indexing of your records by search
  engines) or by web browsers (allowing users of reference management tools to
  easily import metadata into their library). Supported schemes are:
    - [OpenURL COinS][COinS], on search results pages and individual
      bibliographic record pages. COinS is recognized by [many reference
      management tools][COinS_clients], including the [Zotero
      Connector][Zotero_Connector] browser extension.
    - Highwire Press tags on bibliographic record pages for books, conference
      papers, journal articles, reports, and theses. These tags are recommended
      for indexing by [Google Scholar][HighwirePress_Google]. Many databases and
      reference management tools also recognize them, including the [Zotero
      Connector][Zotero_Connector] browser extension.
- **Web feeds**: users of news aggregators or feed readers may get updates when
  new bibliographic records are added. They may subscribe to the main feed or to
  one or more custom feeds.
    - The main feed lists the most recently added bibliographic records.
    - Any search page has a related custom feed that lists the most recently
      added bibliographic records that match the search criteria. Thus, a user
      can obtain a custom feed for a particular area of interest simply by
      entering keywords to search and/or selecting filters.
    - Feeds are provided in the [Atom syndication format][Atom].
    - Basic metadata is provided directly in the feeds, using both Atom and
      unqualified [Dublin Core][Dublin_Core] elements.
    - An age limit can be configured to exclude older items from feeds. This is
      useful for bibliographies that are frequently updated and intended to
      highlight recent literature. All resources remain visible through the
      search interface regardless of age.
- **Sitemap**: an [XML Sitemap][XML_Sitemap] is generated automatically to help
  search engines discover your bibliographic records.
- **Exporting**: users may export individual records as well as complete
  bibliographies corresponding to search results. By default, download links are
  provided for the RIS and BibTeX formats, but [any format supported by the
  Zotero API][Zotero_export] can be configured.
- **Printing**: stylesheets are provided for printing individual bibliographic
  records as well as lists of search results. When printing search results, all
  results are printed (not just the current page of results).
- **Notes and attachments**: notes, attached files, and attached links to URIs
  are synchronized from zotero.org and made available to users of the
  bibliography. Regular expressions may be used to include or exclude such child
  items from the bibliography, based on their tags.
- **DOI, ISBN, and ISSN resolver**: items with one of these identifiers can be
  referenced by appending the identifier to your Kerko site's base URL.
- **Relations**: bibliographic record pages display links to related items, if
  any. You can define relations using Zotero's _Related_ field. Kerko also adds
  the _Cites_ and _Cited by_ relation types, which you can manage in Zotero
  through notes. See the [configuration
  guide](config-guides.md#providing-cites-and-cited-by-relations). Plugins can
  add more relation types.
- **Pages**: basic informational pages can be defined using content from Zotero
  standalone notes (see
  [guide](config-guides.md#creating-custom-content-pages-based-on-zotero-standalone-notes)).
- **Badges**: plugins can add icons to be conditionally displayed next to items.
- **Responsive design**: the simple default implementation works on large
  monitors as well as on small screens. It is based on [Bootstrap].
- **Google Analytics integration**: provide a Google Analytics measurement ID
  for Kerko to include the tracking code in its pages automatically.
- **Customizable front-end**: custom templates can partially or fully override
  the defaults, and provide custom CSS or JavaScript.
- **Plugin system**: more advanced customizations can be implemented through
  plugins.
- **Integration**: as a Flask [blueprint][Flask_blueprint], Kerko can be
  integrated into any Flask application.
- **Command line interface (CLI)**: commands for synchronizing with Zotero,
  deleting Kerko data, and reviewing configuration.
- **Configuration files**: allow separation of configuration from code and
  enable the [Twelve-factor App][Twelve-factor_App] methodology. Environment
  variables and [TOML] configuration files are supported. Secrets,
  host-specific parameters, and general parameters can be configured in
  separate files.
- **Syslog logging** handler (for Unix environments).

## Requirements

Kerko requires Python 3.11 or later.

Required Python packages will be automatically installed when installing Kerko.
The main ones are:

- [Babel]: utilities for internationalization and localization.
- [Bootstrap-Flask]: helper for integrating [Bootstrap].
- [Click]: command line interface creation kit.
- [Flask]: web application framework.
- [Flask-Babel]: integration of Flask and Babel.
- [Flask-WTF]: integration of Flask and WTForms.
- [Jinja2]: template engine.
- [Karboni]: mirroring a Zotero library to a SQL database.
- [Pluggy]: plugin management and hook calling.
- [Pydantic]: configuration parsing and validation.
- [w3lib]: URL and HTML manipulation utilities.
- [Werkzeug]: WSGI web application library (also required by Flask).
- [WhiteNoise]: static file serving.
- [Whoosh]: a pure-Python library for full-text indexing and search.
- [WTForms]: web forms validation and rendering library.

The following front-end resources are loaded from CDNs by Kerko's default
templates (but could be completely removed or replaced in custom templates):

- [Bootstrap]: front-end component library for web applications.
- [FontAwesome]: beautiful open source icons.
- [jQuery]: JavaScript library (required by Bootstrap).
- [Popper.js]: JavaScript library for handling tooltips, popovers, etc. (used by
  Bootstrap).

## Known limitations

Before choosing Kerko for your project, you might want to review the following
known limitations of Kerko:

- Kerko can handle relatively large bibliographies (it has been tested with over
  15,000 references). However, response times are affected more by the number of
  distinct facet values than by the number of records. For best performance, we
  recommend limiting the number of distinct facet values to a few hundred.
- Kerko can only manage a single bibliography per instance.
- Although Kerko can be integrated into a multilingual web application in which
  visitors can select a language, Zotero does not provide a way to manage tags or
  collections in multiple languages. Thus, there is no easy way for Kerko to
  translate those names in multiple languages.
- Whoosh does not provide much out-of-the-box support for non-Western languages.
  Therefore, search might not work very well with such languages.
- Zotero is the sole reference management tool supported as a back-end to Kerko.

[Atom]: https://en.wikipedia.org/wiki/Atom_(web_standard)
[Babel]: https://pypi.org/project/Babel/
[BM25F]: https://en.wikipedia.org/wiki/Okapi_BM25
[Bootstrap]: https://getbootstrap.com/
[Bootstrap-Flask]: https://pypi.org/project/Bootstrap-Flask/
[Click]: https://pypi.org/project/click/
[COinS]: https://en.wikipedia.org/wiki/COinS
[COinS_clients]: https://en.wikipedia.org/wiki/COinS#Client_tools
[CSL]: https://citationstyles.org/
[Dublin_Core]: https://en.wikipedia.org/wiki/Dublin_Core
[Faceted classification]: https://en.wikipedia.org/wiki/Faceted_classification
[Flask]: https://pypi.org/project/Flask/
[Flask_blueprint]: https://flask.palletsprojects.com/en/latest/blueprints/
[Flask-Babel]: https://pypi.org/project/Flask-Babel/
[Flask-WTF]: https://pypi.org/project/Flask-WTF/
[FontAwesome]: https://fontawesome.com/icons
[HighwirePress_Google]: https://scholar.google.ca/intl/en/scholar/inclusion.html#indexing
[Jinja2]: https://pypi.org/project/Jinja2/
[jQuery]: https://jquery.com/
[Karboni]: https://github.com/whiskyechobravo/karboni
[Kerko]: https://github.com/whiskyechobravo/kerko
[Kerko_demo]: https://demo.kerko.whiskyechobravo.com
[Kerko_email]: mailto:kerko@whiskyechobravo.com
[Kerko_translations]: https://github.com/whiskyechobravo/kerko/tree/main/src/kerko/translations
[Popper.js]: https://popper.js.org/
[Pluggy]: https://pypi.org/project/pluggy/
[Pydantic]: https://pypi.org/project/pydantic/
[Python]: https://www.python.org/
[Snowball]: https://snowballstem.org/
[TOML]: https://toml.io/
[Twelve-factor_App]: https://12factor.net/config
[w3lib]: https://pypi.org/project/w3lib/
[Werkzeug]: https://pypi.org/project/Werkzeug/
[WhiteNoise]: https://pypi.org/project/whitenoise/
[Whoosh]: https://pypi.org/project/Whoosh/
[WTForms]: https://pypi.org/project/WTForms/
[XML_Sitemap]: https://www.sitemaps.org/
[Zotero]: https://www.zotero.org/
[Zotero_Connector]: https://www.zotero.org/download/connectors
[Zotero_demo]: https://www.zotero.org/groups/2348869/kerko_demo/items
[Zotero_export]: https://www.zotero.org/support/dev/web_api/v3/basics#export_formats
[Zotero_schema]: https://api.zotero.org/schema
[Zotero_styles]: https://www.zotero.org/styles/
[Zotero_web_api]: https://www.zotero.org/support/dev/web_api/start
