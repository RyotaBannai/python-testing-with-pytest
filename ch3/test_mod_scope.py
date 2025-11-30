from pathlib import Path
from tempfile import TemporaryDirectory

import cards
import pytest


@pytest.fixture(scope="module")
def cards_db():
    with TemporaryDirectory() as db_dir:
        db_path = Path(db_dir)
        db = cards.CardsDB(db_path)
        yield db
        db.close()


def test_empty(cards_db):
    assert cards_db.count() == 0


def test_non_empty(cards_db):
    cards_db.add_card(cards.Card("first"))
    cards_db.add_card(cards.Card("second"))
    assert cards_db.count() == 2


def test_non_empty2(cards_db):
    # module scoped, so previous tests' cards remain
    cards_db.add_card(cards.Card("third"))
    cards_db.add_card(cards.Card("fourth"))
    assert cards_db.count() == 4
