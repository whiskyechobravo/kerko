[![License](https://img.shields.io/pypi/l/kerko)][Kerko]
[![Version](https://img.shields.io/pypi/v/kerko?color=informational)][Kerko_pypi]
[![Tests status](https://github.com/whiskyechobravo/kerko/workflows/tests/badge.svg)][Kerko_actions]

# Kerko

[Kerko] is a web application that can provide a user-friendly search and
browsing interface for a bibliography that is managed with the [Zotero]
reference manager.

The combination of Kerko and Zotero gives you the best of both worlds: a rich
but easy-to-use web interface for end users of the bibliography, and a
well-established and powerful reference management tool for individuals or teams
working on the bibliography's content.

## Demo site

A [demo site][Kerko_demo] is available for you to try. You may also view the
[Zotero library][Zotero_demo] that contains the source data for the demo site.

## Powered by Kerko

Here are some sites that are powered by Kerko:

- [Bibliographie francophone sur l’archivistique](https://bibliopiaf.ebsi.umontreal.ca/)
- [Bibliographie sur l’histoire de Montréal](https://bibliographies.uqam.ca/bhm/)
- [Bibliothèque de l’Observatoire FORCES-Santé](https://bibliotheque.forces-sante.ca/)
- [Community Knowledge Open Library on English-Speaking Quebec](https://ckol.quescren.ca/)
- [Gaius : Conception et évaluation d’un nouveau modèle d’indexation de la documentation juridique - Bibliographie](https://gaius.ebsi.umontreal.ca/bibliographie/)
- [Lipedema Foundation LEGATO Lipedema Library](https://library.lipedema.org/)
- [Rights and Records Knowledge Base](https://rightsandrecords.ica.org/)
- [Transitional Justice Evaluation Tools Reference Library](https://library.transitionaljusticedata.org/)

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
  define additional facets modeled on collections and subcollections. Any
  top-level collection can be selected to become a facet, and subcollections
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
  additional translations using gettext-compatible tools. Note you should also
  consider the locales supported by the [Zotero Data Schema][Zotero_schema] (it
  provides names for the fields, item types, and creator types displayed by
  Kerko), and language analysis supported by the underlying Whoosh search engine
  (ar, da, nl, en, fi, fr, de, hu, it, no, pt, ro, ru, es, sv, tr).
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
  through notes. Plugins can add more relation types.
- **Pages**: basic informational pages can be defined using content from Zotero
  standalone notes.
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

## Learn more

Please refer to the [documentation][Kerko_documentation] for more details.

[Atom]: https://en.wikipedia.org/wiki/Atom_(web_standard)
[BM25F]: https://en.wikipedia.org/wiki/Okapi_BM25
[Bootstrap]: https://getbootstrap.com/
[CSL]: https://citationstyles.org/
[COinS]: https://en.wikipedia.org/wiki/COinS
[COinS_clients]: https://en.wikipedia.org/wiki/COinS#Client_tools
[Dublin_Core]: https://en.wikipedia.org/wiki/Dublin_Core
[Faceted classification]: https://en.wikipedia.org/wiki/Faceted_classification
[Flask]: https://pypi.org/project/Flask/
[Flask_blueprint]: https://flask.palletsprojects.com/en/latest/blueprints/
[Kerko]: https://github.com/whiskyechobravo/kerko
[Kerko_actions]: https://github.com/whiskyechobravo/kerko/actions
[Kerko_demo]: https://demo.kerko.whiskyechobravo.com
[Kerko_documentation]: https://whiskyechobravo.github.io/kerko/
[Kerko_pypi]: https://pypi.org/project/Kerko/
[Kerko_translations]: https://github.com/whiskyechobravo/kerko/tree/main/src/kerko/translations
[Snowball]: https://snowballstem.org/
[TOML]: https://toml.io/
[Twelve-factor_App]: https://12factor.net/config
[Whoosh]: https://pypi.org/project/Whoosh/
[XML_Sitemap]: https://www.sitemaps.org/
[Zotero]: https://www.zotero.org/
[Zotero_Connector]: https://www.zotero.org/download/connectors
[Zotero_demo]: https://www.zotero.org/groups/2348869/kerko_demo/items
[Zotero_export]: https://www.zotero.org/support/dev/web_api/v3/basics#export_formats
[Zotero_schema]: https://api.zotero.org/schema
[Zotero_styles]: https://www.zotero.org/styles/
