"""Keyword-driven tests. The steps are in test_data/keyword_tests.json."""
import pytest

from keywords.keyword_engine import KeywordEngine
from utils.data_reader import read_json

SCRIPTS = read_json("keyword_tests.json")


@pytest.mark.parametrize("name", list(SCRIPTS))
def test_keyword_script(page, name):
    KeywordEngine(page).run(SCRIPTS[name])
