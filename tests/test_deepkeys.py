import pytest

from deepkeys import deep_keys


def test_basic_nested_dict():
    got = deep_keys({"a": {"b": 1, "c": 2}, "d": 3})
    assert got == ["a.b", "a.c", "d"]


def test_empty_dict():
    assert deep_keys({}) == []


def test_non_dict_raises_typeerror():
    with pytest.raises(TypeError):
        deep_keys(42)


def test_cyclic_dict():
    d: dict = {"a": {}}
    d["a"]["self"] = d["a"]
    result = deep_keys(d)
    assert isinstance(result, list)
    # The cyclic reference should be skipped, result should be empty
    assert result == []


def test_deeper_cyclic_dict():
    d: dict = {"a": {"b": 1}}
    d["a"]["c"] = d["a"]
    result = deep_keys(d)
    assert isinstance(result, list)
    # b should be emitted, c should be skipped
    assert "a.b" in result
    assert "a.c" not in result


def test_self_referencing_root():
    d: dict = {"x": 1}
    d["y"] = d
    result = deep_keys(d)
    assert isinstance(result, list)
    assert "x" in result
    assert "y" not in result