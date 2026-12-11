"""
Integration tests for the searcher.
"""

from flask import request
from whoosh.filedb.filestore import RamStorage

from kerko.criteria import create_search_criteria
from kerko.index import open_index
from kerko.searcher import Searcher
from kerko.shortcuts import composer
from tests.base import SyncIndexTestCase


class MissingFacetValueTestCase(SyncIndexTestCase):
    """Test filtering on a facet's missing value."""

    fixture_name = "dummy"
    sync_on_setup_class = False

    def setUp(self):
        storage = RamStorage()
        self.index = storage.create_index(composer().schema)
        with self.index.writer() as writer:
            writer.add_document(id="YEAR2020", item_type="journalArticle", facet_year="2020")
            writer.add_document(id="NOYEAR", item_type="journalArticle")

    def test_missing_facet_value_filter(self):
        """A missing value filter must be applied and shown as active."""
        with self.app.test_request_context(f"{self.url_prefix}/?year="):
            criteria = create_search_criteria(request.args)
            self.assertEqual(criteria.filters.getlist("year"), [""])
            self.assertTrue(criteria.is_searching())

            with Searcher(self.index) as searcher:
                results = searcher.search(
                    filters=criteria.filters,
                    reject_any={"item_type": ["note", "attachment"]},
                    limit=None,
                    faceting=True,
                )
                self.assertEqual(results.item_count, 1)
                self.assertEqual(
                    results.items(composer().select_fields(["id"]))[0]["id"],
                    "NOYEAR",
                )

                facets = results.facets(composer().facets, criteria)
                checked_items = [item for item in facets["facet_year"] if item["remove_url"]]
                self.assertEqual(len(checked_items), 1)
                self.assertEqual(checked_items[0]["count"], 1)

    def test_empty_keywords_are_ignored(self):
        """Empty keyword values must still be ignored."""
        with self.app.test_request_context(f"{self.url_prefix}/?all="):
            criteria = create_search_criteria(request.args)
            self.assertEqual(criteria.keywords.getlist("all"), [])
            self.assertFalse(criteria.is_searching())


class SearcherReuseTestCase(SyncIndexTestCase):
    """Test that successive searches on a same Searcher are independent."""

    fixture_name = "dummy"

    def test_filters_do_not_persist(self):
        """A filter given to a search must not apply to the next one."""
        with Searcher(open_index()) as searcher:
            unfiltered_count = searcher.search(limit=None).item_count
            filtered_count = searcher.search(
                limit=None,
                require_all={"item_type": ["journalArticle"]},
            ).item_count
            self.assertLess(
                filtered_count,
                unfiltered_count,
                "Test requires a filter that actually rejects some items",
            )
            self.assertEqual(searcher.search(limit=None).item_count, unfiltered_count)

    def test_faceting_does_not_persist(self):
        """Faceting requested for a search must not apply to the next one."""
        with (
            self.app.test_request_context(f"{self.url_prefix}/"),
            Searcher(open_index()) as searcher,
        ):
            criteria = create_search_criteria()
            faceted = searcher.search(limit=None, faceting=True)
            self.assertNotEqual(faceted.facets(composer().facets, criteria), {})
            unfaceted = searcher.search(limit=None, faceting=False)
            self.assertEqual(unfaceted.facets(composer().facets, criteria), {})
