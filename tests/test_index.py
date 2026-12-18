"""Test cho Tuần 1 - Bài 6. Đừng sửa file này - hãy sửa code cho tới khi test xanh."""
import json
from pathlib import Path

from tinysearch.index import build_index, search, tokenize

DATA = Path(__file__).parent.parent / "data" / "sample_docs.json"


def load_docs():
    with open(DATA, encoding="utf-8") as f:
        return {int(k): v for k, v in json.load(f).items()}


def test_tokenize_basic():
    assert tokenize("Hà Nội, thủ đô!") == ["hà", "nội", "thủ", "đô"]


def test_tokenize_extra_spaces():
    assert tokenize("  Python   là  ") == ["python", "là"]


def test_index_structure():
    index = build_index({0: "a b", 1: "b c"})
    assert index == {"a": {0}, "b": {0, 1}, "c": {1}}


def test_search_two_words():
    index = build_index(load_docs())
    assert search("việt nam", index) == {0, 1}
    assert search("ngôn ngữ", index) == {2, 3}


def test_search_word_order_does_not_matter():
    index = build_index(load_docs())
    assert search("truy xuất thông tin", index) == {3, 4}


def test_search_case_and_punctuation():
    index = build_index(load_docs())
    assert search("PYTHON!", index) == {2}


def test_search_not_found():
    index = build_index(load_docs())
    assert search("java", index) == set()
    assert search("python java", index) == set()
