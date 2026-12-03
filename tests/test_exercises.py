"""Self-check tests for Week 3: Data structures."""

import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from exercises import (
    add_item,
    average_scores,
    cart_total,
    common_items,
    remove_duplicates,
    remove_item,
    top_student,
    word_frequencies,
)


# --- Shopping cart -------------------------------------------------------------

def test_add_item_new():
    cart = add_item({}, "milk", 2.5)
    assert cart == {"milk": {"price": 2.5, "qty": 1}}


def test_add_item_with_qty():
    cart = add_item({}, "eggs", 4.0, qty=2)
    assert cart == {"eggs": {"price": 4.0, "qty": 2}}


def test_add_item_existing_increases_qty():
    cart = {"milk": {"price": 2.5, "qty": 1}}
    cart = add_item(cart, "milk", 2.5, qty=3)
    assert cart["milk"]["qty"] == 4
    assert cart["milk"]["price"] == 2.5


def test_remove_item():
    cart = {"milk": {"price": 2.5, "qty": 1}, "bread": {"price": 3.0, "qty": 1}}
    cart = remove_item(cart, "milk")
    assert cart == {"bread": {"price": 3.0, "qty": 1}}


def test_remove_item_missing_is_not_an_error():
    cart = {"bread": {"price": 3.0, "qty": 1}}
    assert remove_item(cart, "milk") == {"bread": {"price": 3.0, "qty": 1}}


def test_cart_total():
    cart = {"milk": {"price": 2.5, "qty": 2}, "bread": {"price": 3.0, "qty": 1}}
    assert cart_total(cart) == pytest.approx(8.0)


def test_cart_total_empty():
    assert cart_total({}) == pytest.approx(0.0)


def test_cart_total_rounding():
    cart = {"candy": {"price": 0.1, "qty": 3}}
    assert cart_total(cart) == pytest.approx(0.3)


# --- Word frequency counter -------------------------------------------------------

def test_word_frequencies_basic():
    assert word_frequencies("the cat and the dog") == {
        "the": 2,
        "cat": 1,
        "and": 1,
        "dog": 1,
    }


def test_word_frequencies_case_insensitive():
    assert word_frequencies("Hello hello HELLO") == {"hello": 3}


def test_word_frequencies_ignores_punctuation():
    assert word_frequencies("Hello, world! Hello.") == {"hello": 2, "world": 1}


def test_word_frequencies_empty():
    assert word_frequencies("") == {}


# --- Student records ----------------------------------------------------------------

RECORDS = [
    {"name": "Ana", "scores": [80, 100]},
    {"name": "Ben", "scores": [70, 90, 80]},
    {"name": "Cleo", "scores": [95]},
]


def test_average_scores():
    result = average_scores(RECORDS)
    assert result["Ana"] == pytest.approx(90.0)
    assert result["Ben"] == pytest.approx(80.0)
    assert result["Cleo"] == pytest.approx(95.0)


def test_average_scores_empty_records():
    assert average_scores([]) == {}


def test_average_scores_student_with_no_scores():
    assert average_scores([{"name": "Dan", "scores": []}]) == {"Dan": 0.0}


def test_top_student():
    assert top_student(RECORDS) == "Cleo"


def test_top_student_single_record():
    assert top_student([{"name": "Ana", "scores": [50]}]) == "Ana"


def test_top_student_no_records():
    assert top_student([]) is None


# --- Sets drills -----------------------------------------------------------------------

def test_remove_duplicates_numbers():
    assert remove_duplicates([1, 2, 2, 3, 1]) == [1, 2, 3]


def test_remove_duplicates_preserves_order():
    assert remove_duplicates(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]


def test_remove_duplicates_no_duplicates():
    assert remove_duplicates([1, 2, 3]) == [1, 2, 3]


def test_remove_duplicates_empty():
    assert remove_duplicates([]) == []


def test_common_items():
    assert common_items([1, 2, 3], [2, 3, 4]) == {2, 3}


def test_common_items_words():
    assert common_items(["a", "b"], ["b", "c"]) == {"b"}


def test_common_items_none_in_common():
    assert common_items([1, 2], [3, 4]) == set()


def test_common_items_with_duplicates():
    assert common_items([1, 1, 2], [1, 3]) == {1}
